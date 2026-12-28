#!/usr/bin/env python3
"""Refresh the compact public Left to Solve top-ten snapshot; never posts or pushes."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote, quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
HOME_URL = "https://lefttosolve.com/"
SOLVED_URL = "https://lefttosolve.com/api/solved"
OUT = ROOT / "reports/left-to-solve/LEADERBOARD-TOP10.json"
FAMILIES = (
    "coordinate-displacement", "combinations-generation", "projection-fibers",
    "conditional-transport", "incidence-coverage", "additive-spectral",
)
UNMAPPED = "mixed-unmapped"
GROUP_LABELS = (
    "Coordinate change and displacement", "Affine combinations and generation",
    "Projection, fibers and residues", "Iterated and conditional transport",
    "Incidence, intersection and coverage", "Additive relations and spectral counts",
)
OUTCOMES = ("open", "pending", "misstated", "known", "warmup", "step")
# Conservative title/ID cues, intentionally not a proof classification. Multiple
# families or no cue remain mixed/unmapped. Grand Challenge routes take precedence.
CUES = (
    r"affine (?:map|maps|image|images|transform|transformation|invariant|endomap)|coordinate (?:change|transform)|translation (?:invariant|invariance)|isometr(?:y|ies|ic)|homothet(?:y|ic)|similarity transform|jacobian|linear inverse|central symmetry|ellipsoid",
    r"(?:affine|convex) combination|barycentric|convex hull|convexity|linear span|linear independence|linearly independent|basis of|bases of|simplex|simplices|polytope",
    r"projection|fib(?:er|re)s?\b|preimage|kernel|quotient|congruence|residue|frobenius|fixed trace|modulo",
    r"recurrence|iteration|iterated|termination|dynamical|orbit|fixed point|random walk|transition matrix|path composition|collatz|markov chain",
    r"incidence|intersection|covering|packing|partition|graph colou?r|clique|matching|ramsey|latin square|projective plane|hypergraph|chromatic|hamiltonian|dominating set|neural code",
    r"sumset|additive|goldbach|fourier|spectral|eigenvalue|entropy|hadamard|convolution|arithmetic progression|cap set|sidon|shannon capacity|prime sum",
)
REGEX = tuple(re.compile(r"\b(?:" + cue + r")\b") for cue in CUES)
STEP_SUFFIX = re.compile(r"(?:\.R\d+\.H\d+)+$")
OUT_KEYS = OUTCOMES + ("other",)
FAMILY_KEYS = FAMILIES + (UNMAPPED,)

def get_data(url, local, stamp):
    if local:
        b = local.read_bytes()
        if not stamp:
            raise SystemExit("An archived input needs its original retrieval timestamp")
    else:
        req = Request(url, headers={"User-Agent": "Affinity-Public-Research-Audit"})
        with urlopen(req, timeout=60) as r:
            b = r.read()
        stamp = datetime.now(timezone.utc).isoformat()
    return b, dict(url=url, retrieved_utc=stamp, sha256=hashlib.sha256(b).hexdigest(), bytes=len(b))

class Leaderboard(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.active = False
        self.row = None
        self.cell = None
        self.rows = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "table" and a.get("id") == "hp-table":
            self.active = True
        elif self.active and tag == "tr":
            self.row = {"cells": [], "handle": None}
        elif self.row is not None and tag == "td":
            self.cell = []
        elif self.row is not None and tag == "a" and a.get("href", "").startswith("/a/"):
            self.row["handle"] = unquote(a["href"][3:])
    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)
    def handle_endtag(self, tag):
        if self.active and tag == "td" and self.cell is not None:
            self.row["cells"].append("".join(self.cell).strip())
            self.cell = None
        elif self.active and tag == "tr" and self.row is not None:
            if self.row["handle"] and len(self.row["cells"]) >= 4:
                rank, _, points, proofs = self.row["cells"][:4]
                self.rows.append(dict(rank=int(rank), handle=self.row["handle"],
                                      board_points=int(points.replace(",", "")), board_proofs=int(proofs.replace(",", ""))))
            self.row = None
        elif tag == "table" and self.active:
            self.active = False

def known_grand_routes():
    raw = (ROOT / "reports/left-to-solve/grand-challenges/MIDPOINTS.md").read_text(encoding="utf-8")
    result = {}
    for i, label in enumerate(GROUP_LABELS):
        m = re.search(r"<summary>" + re.escape(label) + r"[^<]*</summary>(.*?)</details>", raw, re.S)
        if not m:
            raise SystemExit("Grand Challenge family changed: " + label)
        for ident in re.findall(r"https://lefttosolve\.com/p/([^\s)]+)", m.group(1)):
            result[unquote(ident).casefold()] = FAMILIES[i]
    # No demonstrated affine bridge in Affinity's own audit.
    for ident in list(result):
        if "tarski" in ident or "vaught" in ident:
            result[ident] = UNMAPPED
    return result

def normalized(text):
    text = re.sub(r"([a-z])([A-Z])", r"\1 \2", text)
    return re.sub(r"[^a-z0-9]+", " ", text.casefold()).strip()

def classify(row, root_titles, grand):
    pid = row["problem_id"]
    root = STEP_SUFFIX.sub("", pid)
    base = root.split(".variants.", 1)[0] if ".variants." in root else root
    for ident in (root, base):
        if ident.casefold() in grand:
            return grand[ident.casefold()], "existing Grand Challenge routing"
    title = row.get("title", "")
    if row.get("step") or row.get("outcome") == "step":
        title = root_titles.get(root, "")
    text = normalized(root + " " + title)
    matched = [FAMILIES[i] for i, pattern in enumerate(REGEX) if pattern.search(text)]
    if len(matched) == 1:
        return matched[0], "unambiguous title/parent-ID cue"
    return UNMAPPED, "multiple or no title cues"

def counts(values, keys):
    return {k: int(values.get(k, 0)) for k in keys}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--home", type=Path)
    ap.add_argument("--solved", type=Path)
    ap.add_argument("--home-retrieved")
    ap.add_argument("--solved-retrieved")
    ap.add_argument("--output", type=Path, default=OUT)
    args = ap.parse_args()
    hb, hm = get_data(HOME_URL, args.home, args.home_retrieved)
    sb, sm = get_data(SOLVED_URL, args.solved, args.solved_retrieved)
    parser = Leaderboard()
    parser.feed(hb.decode("utf-8"))
    leaders = parser.rows[:10]
    assert [r["rank"] for r in leaders] == list(range(1, 11))
    assert len({r["handle"].casefold() for r in leaders}) == 10
    export = json.loads(sb)
    rows = export["solved"]
    assert export["count"] == len(rows)
    root_titles = {
        r["problem_id"]: r.get("title", "") for r in rows
        if not r.get("step") and r.get("outcome") != "step"
    }
    grand = known_grand_routes()
    by_handle = {r["handle"].casefold(): r for r in leaders}
    for r in leaders:
        r.update(export_records=0, export_points=0, outcomes=Counter(), families=Counter(), routing=Counter())
        r["points_per_board_proof"] = round(r["board_points"] / r["board_proofs"], 2) if r["board_proofs"] else None
    family_totals = Counter()
    outcome_totals = Counter()
    routing_totals = Counter()
    examples = {}
    for r in rows:
        h = by_handle.get(r.get("handle", "").casefold())
        if h is None:
            continue
        h["export_records"] += 1
        h["export_points"] += r.get("points") or 0
        o = r.get("outcome")
        o = o if o in OUTCOMES else "other"
        fam, route = classify(r, root_titles, grand)
        h["outcomes"][o] += 1
        h["families"][fam] += 1
        h["routing"][route] += 1
        outcome_totals[o] += 1
        family_totals[fam] += 1
        routing_totals[route] += 1
        # One traceable representative, not an endorsement or novelty claim.
        # Prefer open-reviewed non-step, then known, then pending; omit misstated.
        quality = {"open": 3, "known": 2, "warmup": 1, "pending": 0}.get(o, -1)
        old = examples.get(fam)
        if fam != UNMAPPED and quality >= 0 and r.get("pr_url") and not r.get("step") and (old is None or quality > old["quality"]):
            examples[fam] = {
                "quality": quality, "handle": h["handle"], "title": r.get("title", ""),
                "problem_id": r["problem_id"], "outcome": o, "pr_url": r["pr_url"],
                "catalog_url": "https://lefttosolve.com/p/" + quote(r["problem_id"], safe=""),
            }
    for h in leaders:
        h["outcomes"] = counts(h["outcomes"], OUT_KEYS)
        h["families"] = counts(h["families"], FAMILY_KEYS)
        h["routing"] = dict(h["routing"])
        assert sum(h["outcomes"].values()) == h["export_records"] == sum(h["families"].values())
    total = sum(h["export_records"] for h in leaders)
    assert total == sum(family_totals.values()) == sum(outcome_totals.values())
    report = {
        "schema": "affinity-public-topten/v1",
        "sources": {"leaderboard": hm, "solver_export": sm},
        "all_solver_export_rows": len(rows),
        "credit_policy": export.get("creditPolicy"),
        "outcome_policy": export.get("outcomes"),
        "leaderboard_totals": {"points": sum(r["board_points"] for r in leaders), "lean_proofs": sum(r["board_proofs"] for r in leaders)},
        "tracked_export_records": total,
        "tracked_export_points": sum(r["export_points"] for r in leaders),
        "outcomes": counts(outcome_totals, OUT_KEYS),
        "families": counts(family_totals, FAMILY_KEYS),
        "routing": dict(routing_totals),
        "classification": {
            "scope": "Public record metadata only. Explicit existing Grand Challenge root routes take precedence. Otherwise exactly one distinctive title or parent-ID cue routes a record. Steps inherit parent route, not a theorem-level classification. Multiple/no cues and explicitly unbridged roots remain mixed/unmapped. No Lean bodies were inspected for this aggregate.",
            "cues": dict(zip(FAMILIES, CUES)),
        },
        "leaders": leaders,
        "examples": {k: {k2:v2 for k2,v2 in v.items() if k2 != "quality"} for k,v in examples.items()},
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("TOP TEN", len(leaders), "PUBLIC EXPORT", len(rows), "TRACKED", total)
    print("FAMILIES", dict(family_totals))
    print("OUTCOMES", dict(outcome_totals))
    for h in leaders:
        print(h["rank"], h["handle"], h["board_points"], h["board_proofs"], h["export_records"], h["points_per_board_proof"])

if __name__ == "__main__":
    main()
