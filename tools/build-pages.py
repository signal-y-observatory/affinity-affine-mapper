from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import quote, urlsplit
import argparse, html, re, subprocess, posixpath, json
import markdown

# All prose and mathematical examples come from README.md.
# The generator supplies compact presentation and links; pending obligations have their own Markdown source.
REPO = "https://github.com/signal-y-observatory/affinity-affine-mapper"
parser = argparse.ArgumentParser()
parser.add_argument("--preview", type=Path)
parser.add_argument("--check", action="store_true", help="Fail if the generated page differs from the committed HTML")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
source = root / "README.md"
readme = source.read_text(encoding="utf-8")
title_match = re.match(r"^# ([^\n]+)", readme)
assert title_match, "README must begin with a title"
title = title_match.group(1)
# Use the affine explanation from the README for the search/link description.
description = next((p.replace("$", "") for p in readme.split("\n\n")
                    if p.startswith("An affine map has the form ")), title)
readme_blob = subprocess.check_output(["git", "hash-object", str(source)], cwd=root, text=True).strip()
paths = set(subprocess.check_output(["git", "ls-files", "--cached"], cwd=root, text=True, encoding="utf-8").splitlines())

def rewrite_link(m, base="."):
    label, target = m.group(1), m.group(2)
    parts = urlsplit(target)
    if parts.scheme or target.startswith("#"):
        return m.group(0)
    path = posixpath.normpath(posixpath.join(base, parts.path))
    assert path in paths or any(p.startswith(path.rstrip("/") + "/") for p in paths), "Missing repository link: " + path
    dest = REPO + "/blob/main/" + quote(path, safe="/")
    if parts.fragment:
        dest += "#" + parts.fragment
    return "[" + label + "](" + dest + ")"

body = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", rewrite_link, readme)
body = body.replace("<details>", '<details markdown="1">')
# The one repository self-link is unnecessary in the page it points to.
owner, slug = REPO.rstrip("/").split("/")[-2:]
page_url = f"https://{owner}.github.io/{slug}/"
entry_line = f"[Enter.]({page_url})" + chr(10)
assert body.count(entry_line) == 1, "Expected one README entry link to strip from Pages"
body = body.replace(entry_line, "", 1)
def math(m):
    return '<span class="math">' + html.escape(m.group(1).replace("\\to", "→").replace("-", "−")) + "</span>"
body = re.sub(r"\$([^$\n]+)\$", math, body)
canonical = markdown.markdown(body, extensions=["tables", "fenced_code", "toc", "md_in_html"], output_format="html5")
# Style the original heading and first paragraph, never substitute their words.
hero = re.match(r"(<h1[^>]*>.*?</h1>)\s*(<p>.*?</p>)", canonical, re.S)
assert hero, "README header must include an introductory paragraph"
heading, lead = hero.groups()
heading_id = re.search(r'id="([^"]+)"', heading).group(1)
# Nest long arguments in native disclosures, preserving their original HTML,
# headings, exact math and links. The core remains visible without interaction.
def nest(label, content):
    return ('<details class="reference" data-page-wrapper><summary data-page-label>'
            + html.escape(label) + '</summary>\n' + content
            + '</details><!-- /page-wrapper -->\n')

rest = canonical[hero.end():]
parts = re.split(r'(?=<h2 id="[^"]+">)', rest)
introduction = parts[0]
intro = re.match(r"\s*<p>.*?</p>", introduction, re.S)
assert intro, "Missing core introduction"
assert len(parts) > 2, "Expected original article sections"
core = ('<section class="hero" aria-labelledby="' + heading_id + '">' + heading + "\n"
        + lead.replace("<p>", '<p class="lead">', 1) + "</section>" + introduction[:intro.end()]
        + nest("How the method transfers and verifies", introduction[intro.end():]))
references = []
for part in parts[1:]:
    match = re.match(r'<h2 id="([^"]+)">(.*?)</h2>', part, re.S)
    assert match, "Missing original section heading"
    anchor, label = match.groups()
    label = html.unescape(re.sub(r"<[^>]+>", "", label))
    if anchor == "example":
        prefix = re.match(r'<h2[^>]*>.*?</h2>\s*<p>.*?</p>\s*<p>.*?</p>', part, re.S)
        assert prefix, "Missing core example"
        core += part[:prefix.end()] + nest("Why original scope matters", part[prefix.end():])
    elif anchor == "why-affine-work-is-faster":
        # Retain the speed rationale and affine-map identity; nest the longer worked comparisons.
        prefix = re.match(r'<h2[^>]*>.*?</h2>\s*<p>.*?</p>\s*<p>.*?</p>', part, re.S)
        assert prefix, "The core affine explanation must remain visible"
        core += part[:prefix.end()]
        references.append(nest("Worked speed comparisons", part[prefix.end():]))
    else:
        references.append(nest(label, part))
assert references, "No nested reference material"
reference_html = "".join(references)
rendered = core + reference_html
# Pending proofs are a project ledger rather than README prose. Keep this
# separate so users can update the exact outstanding obligation independently.
pending_source = root / "reports" / "left-to-solve" / "PENDING.md"
pending_markdown = pending_source.read_text(encoding="utf-8")
pending_markup = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)",
                        lambda m: rewrite_link(m, "reports/left-to-solve"), pending_markdown)
pending_markup = pending_markup.replace("<details>", '<details markdown="1">')
pending = markdown.markdown(pending_markup, extensions=["tables", "toc", "md_in_html"], output_format="html5")
assert pending.startswith('<h2 id="pending-proofs">'), "Missing pending proofs heading"

# The midpoint audit is the single source for both GitHub and Pages.
# Render both records from their repository Markdown, not copied summaries.
def midpoint_record(path):
    raw = (root / path).read_text(encoding="utf-8")
    directory = posixpath.dirname(path)
    raw = re.sub(r"^# ", "## ", raw, count=1)
    raw = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", lambda m: rewrite_link(m, directory), raw)
    raw = raw.replace("<details>", '<details markdown="1">')
    return markdown.markdown(raw, extensions=["tables", "fenced_code", "toc", "md_in_html"], output_format="html5")

midpoint_overview = midpoint_record("proofs/MIDPOINTS.md")
midpoint_grand = midpoint_record("reports/left-to-solve/grand-challenges/MIDPOINTS.md")
assert midpoint_grand.count("<details>") + midpoint_grand.count('<details markdown="1">') == 6, "Expected six Grand Challenge groups"
assert len(re.findall(r'<strong><a href="https://github.com/signal-y-observatory/affinity-affine-mapper/blob/main/reports/left-to-solve/problems/', midpoint_grand)) == 50, "Expected all 50 original problems"

class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.fragments = []
        self.text = []
        self.structure = []
        self.h1 = 0
        self.audio = 0
        self.audio_sources = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        # Ordered content-bearing elements and links must match too.
        if tag in {"h1", "h2", "h3", "h4", "table", "thead", "tbody", "tr", "th", "td", "details", "summary", "a", "ul", "ol", "li", "p", "pre", "code"}:
            self.structure.append((tag, a.get("href"), a.get("name"), a.get("id")))
        if "id" in a:
            assert a["id"] not in self.ids, "Duplicate id: " + a["id"]
            self.ids.add(a["id"])
        if "name" in a:
            self.ids.add(a["name"])
        if tag == "a" and a.get("href", "").startswith("#"):
            self.fragments.append(a["href"][1:])
        if tag == "h1":
            self.h1 += 1
        if tag == "audio":
            self.audio += 1
            assert "controls" in a and a.get("preload") == "metadata", "Invalid audio controls"
            self.audio_sources.append(a.get("src"))
    def handle_data(self, data):
        self.text.append(data)

# The canonical README must still be present verbatim, once and in its original order.
# Strip only presentation-only disclosure labels; actual README details are untouched.
parity_markup = re.sub(r'<details class="reference" data-page-wrapper><summary data-page-label>.*?</summary>\n',
                       "", rendered, flags=re.S)
parity_markup = parity_markup.replace('</details><!-- /page-wrapper -->\n', "")
source_check = Check()
source_check.feed(canonical)
rendered_check = Check()
rendered_check.feed(parity_markup)
assert " ".join("".join(source_check.text).split()) == " ".join("".join(rendered_check.text).split()), "README/Page content divergence"
assert source_check.structure == rendered_check.structure, "README/Page ordered headings, tables, or links differ"
# The six affine families are the page's single primary research index.
# Every Grand Challenge and every supplemental pending row is routed once;
# the originating Markdown remains untouched and linked from the page.
families = [
    ("coordinate-displacement", "Coordinate change and displacement", "Change the origin or coordinates; keep the directed relationship.", 7),
    ("combinations-generation", "Affine combinations and generation", "Construct from existing points; keep the parent relation.", 3),
    ("projection-fibers", "Projection, fibers and residues", "Change the reading; keep the witness that recovers its source.", 9),
    ("conditional-transport", "Iterated and conditional transport", "Compose admitted steps; keep the intermediate witness.", 11),
    ("incidence-coverage", "Incidence, intersection and coverage", "Change the configuration; keep its actual connections.", 8),
    ("additive-spectral", "Additive relations and spectral counts", "Group sums or spectra; keep the multiplicity and constraints.", 12),
]

def display_text(value):
    return html.unescape(re.sub(r"<[^>]+>", "", value)).strip()

# Extract the existing, source-rendered shared relations. No proof claim is
# introduced by the layout. Each family retains the source's gate and links.
shared_match = re.search(r'(<h2 id="shared-relationships">.*?</h2>\s*)(<table>.*?</table>)',
                         midpoint_overview, re.S)
assert shared_match, "Missing shared-relationship audit"
shared_rows = re.findall(r'<tr>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*<td>(.*?)</td>\s*</tr>',
                         shared_match.group(2), re.S)
assert len(shared_rows) == len(families)
for (slug, name, hint, count), row in zip(families, shared_rows):
    assert display_text(row[0]) == name, "Shared audit family order changed"
midpoint_archive = midpoint_overview[:shared_match.start(2)] + (
    '<p><a href="#affine-families">Shared relationships and remaining gates appear in the six affine families above.</a></p>'
    + midpoint_overview[shared_match.end(2):])

def extract_groups(markup):
    return list(re.finditer(r'<details>\s*<summary>(.*?)</summary>\s*<ul>\s*(.*?)\s*</ul>\s*</details>',
                            markup, re.S))
def extract_rows(markup):
    return re.findall(r'<li>(.*?)</li>', markup, re.S)

grand_groups = extract_groups(midpoint_grand)
assert len(grand_groups) == 6
pending_groups = extract_groups(pending)
assert len(pending_groups) == 4
# These 16 existing tracks are routed by their primary mathematical
# relationship, rather than by discipline. Boundaries remain verbatim.
pending_routes = {
    "Odd-cycle Shannon capacity": 5,
    "Erdős 723": 4, "Erdős 724": 4, "Three MOLS at order ten": 4,
    "Erdős 1159": 4, "Cap-set configurations": 5, "Green 50": 5,
    "Covering all but k points": 4,
    "Minimum-area lattice parallelogram": 0,
    "Counting lattice polytopes by volume": 1,
    "Voronoi conjecture": 4, "Affine images of plane sets": 0,
    "Affine invariant of convex bodies": 0,
    "Affine characterization of ellipsoids": 0, "Khintchine divergence": 2,
    "Collatz": 3,
}
routed = [[] for _ in families]
seen = set()
for group in pending_groups:
    for row in extract_rows(group.group(2)):
        title_match = re.search(r'<a\b[^>]*>(.*?)</a>', row, re.S)
        assert title_match
        label = display_text(title_match.group(1))
        assert label in pending_routes and label not in seen, label
        seen.add(label)
        routed[pending_routes[label]].append(row)
assert seen == set(pending_routes), "Missing supplemental track"

def leaf(row, prefix):
    first_link = re.search(r'<a\b[^>]*>(.*?)</a>', row, re.S)
    assert first_link, "Missing original problem link"
    label = display_text(first_link.group(1))
    return ('<details class="leaf"><summary>' + html.escape(label) +
            '</summary><div class="leaf-body">' + row +
            '</div></details>')

family_cards = []
total_grand = 0
for i, ((slug, name, hint, count), row, group) in enumerate(zip(families, shared_rows, grand_groups)):
    assert display_text(group.group(1)).startswith(name), "Grand Challenge family order changed"
    rows = extract_rows(group.group(2))
    assert len(rows) == count, name
    total_grand += len(rows)
    grand_leaves = "".join(leaf(r, "grand") for r in rows)
    supplemental_leaves = "".join(leaf(r, "additional") for r in routed[i])
    family_cards.append(
        '<details class="family" id="' + slug + '">'
        '<summary><span class="family-title">' + html.escape(name) + '</span>'
        '<span class="family-hint">' + html.escape(hint) + '</span>'
        '<span class="family-count">' + str(count) + ' grand · ' + str(len(routed[i])) + ' additional</span></summary>'
        '<div class="family-body"><dl class="relation">'
        '<dt>Shared midpoint</dt><dd>' + row[1] + '</dd>'
        '<dt>Remaining gate</dt><dd>' + row[2] + '</dd></dl>'
        '<details class="family-group"><summary>Grand Challenges · ' + str(count) + '</summary>'
        + grand_leaves + '</details>'
        + ('<details class="family-group"><summary>Additional tracks · ' + str(len(routed[i])) +
           '</summary>' + supplemental_leaves + '</details>' if routed[i] else '')
        + '</div></details>')
assert total_grand == 50 and sum(map(len, routed)) == 16

def without_groups(markup, groups):
    for group in reversed(groups):
        markup = markup[:group.start()] + markup[group.end():]
    return markup

# Retain every row verbatim in a family leaf. Keep the methodology, original
# scope and dated receipt material in the corresponding audit archives.
pending_archive = without_groups(pending, pending_groups)
grand_archive = without_groups(midpoint_grand, grand_groups)
affine_index = ('<section id="affine-families" aria-labelledby="affine-index-title">'
    '<h2 id="affine-index-title">The affine families.</h2>'
    '<p class="index-note">One shared relationship, many original questions. '
    'Open a family to recover the midpoint, the remaining gate and the exact proof targets.</p>'
    + "".join(family_cards) +
    '<p class="index-foot">50 Grand Challenges · 16 additional tracks. These are research tracks, not solved roots or guaranteed submissions.</p></section>')

# Public leaderboard tracking remains a compact disclosure, separate from
# Affinity's own proof claims. Refresh explicitly with tools/refresh-leaderboard.py.
snapshot_path = root / "reports" / "left-to-solve" / "LEADERBOARD-TOP10.json"
board = json.loads(snapshot_path.read_text(encoding="utf-8"))
assert board["schema"] == "affinity-public-topten/v1"
leaders = board["leaders"]
assert [r["rank"] for r in leaders] == list(range(1, 11))
assert len({r["handle"].casefold() for r in leaders}) == 10
assert sum(r["export_records"] for r in leaders) == board["tracked_export_records"]
assert sum(board["families"].values()) == board["tracked_export_records"]
assert sum(board["outcomes"].values()) == board["tracked_export_records"]
assert all(sum(r["families"].values()) == sum(r["outcomes"].values()) == r["export_records"] for r in leaders)
def num(n):
    return f"{n:,}"
outcome_labels = {
    "open": "Open (site-labeled)", "pending": "Statement review pending",
    "misstated": "Mis-stated", "known": "Known", "warmup": "Warmup",
    "step": "Reduction step", "other": "Other",
}
family_labels = {slug: name for slug, name, _, _ in families}
family_labels["mixed-unmapped"] = "Mixed / unmapped"
def outcome_line(counts):
    return " · ".join(html.escape(outcome_labels[key]) + " " + num(value)
                      for key, value in counts.items() if value)
def profile_link(h):
    assert re.fullmatch(r"[A-Za-z0-9-]+", h)
    return '<a href="https://lefttosolve.com/a/' + quote(h, safe="") + '">@' + html.escape(h) + '</a>'
rank_rows = []
track_rows = []
for r in leaders:
    h = r["handle"]
    rank_rows.append(
        '<tr><td>' + str(r["rank"]) + ' ' + profile_link(h) + '</td>'
        '<td>' + num(r["board_points"]) + '</td><td>' + num(r["board_proofs"]) + '</td>'
        '<td>' + f'{r["points_per_board_proof"]:.2f}' + '</td></tr>')
    mapped = " · ".join(html.escape(family_labels[k]) + " " + num(v)
                         for k, v in r["families"].items() if v)
    track_rows.append(
        '<details class="contributor"><summary>' + html.escape(h) + ' · ' + num(r["export_records"]) + ' export records</summary>'
        '<p>' + outcome_line(r["outcomes"]) + '</p><p class="index-note">' + mapped + '</p></details>')
family_count_rows = []
for key, label in family_labels.items():
    label = html.escape(label)
    if key != "mixed-unmapped":
        label = '<a href="#' + key + '">' + label + '</a>'
    family_count_rows.append('<tr><td>' + label + '</td><td>' + num(board["families"][key]) + '</td></tr>')
timestamp = html.escape(board["sources"]["leaderboard"]["retrieved_utc"][:16].replace("T", " ") + " UTC")
export_time = html.escape(board["sources"]["solver_export"]["retrieved_utc"][:16].replace("T", " ") + " UTC")
mapped_total = board["tracked_export_records"] - board["families"]["mixed-unmapped"]
leaderboard_html = (
    '<section id="leaderboard-intake" class="secondary">'
    + nest("Left to Solve · top 10",
        '<p class="index-note">Snapshot ' + timestamp + '. <a href="https://lefttosolve.com/#leaderboard">Live leaderboard</a> · '
        '<a href="https://lefttosolve.com/api/solved">Public solver-of-record export</a> (' + export_time + ')</p>'
        '<table class="leader-ranks"><thead><tr><th>Rank / contributor</th><th>Points</th><th>Lean proofs</th><th>Pts/proof</th></tr></thead><tbody>'
        + "".join(rank_rows) + '</tbody></table>'
        '<p class="index-note">Board totals: ' + num(board["leaderboard_totals"]["points"]) + ' points · ' + num(board["leaderboard_totals"]["lean_proofs"]) + ' Lean proofs.</p>'
        '<h3>Tracked proof records</h3><p><strong>' + num(board["tracked_export_records"]) + '</strong> from the ' + num(board["all_solver_export_rows"]) + '-row public export. These are solver-of-record rows, not the full historical leaderboard totals.</p>'
        '<p class="index-note">' + outcome_line(board["outcomes"]) + '.</p>'
        '<h3>Affine routing · public metadata</h3><p class="index-note">' + num(mapped_total) + ' records routed by existing Grand Challenge parent or one distinctive title/parent-ID cue. Multiple/no cues are kept unmapped. Reduction steps inherit the parent route; no proof-body audit or new proof claim.</p>'
        '<table class="leader-families"><thead><tr><th>Affine family</th><th>Records</th></tr></thead><tbody>'
        + "".join(family_count_rows) + '</tbody></table>'
        '<details><summary>Per-contributor records and outcomes</summary>' + "".join(track_rows) + '</details>'
        '<p class="index-note"><a href="' + REPO + '/blob/main/reports/left-to-solve/LEADERBOARD-TOP10.json">Exact snapshot and routing criteria</a> · <a href="' + REPO + '/blob/main/tools/refresh-leaderboard.py">Refresh script</a>.</p>'
       ) + '</section>')

nav_links = ('<a href="#affine-families">Affine families</a>'
             '<a href="#leaderboard-intake">Top 10</a>'
             '<a href="#math-working-language">Working language</a>'
             '<a href="#pending-ledger">Proof status</a>')

# Preserve the canonical README markup and audit every source link through the
# new disclosure layout. The visible hero stays short; references stay nested.

style="""
:root{color-scheme:dark;--bg:#151515;--fg:#d5d5d2;--bright:#f4f3ef;--muted:#b0b0ad;--line:#3b3b3b;--mono:ui-monospace,"Cascadia Code",Consolas,monospace}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.72 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}
a{color:var(--bright);text-underline-offset:.2em;text-decoration-thickness:1px}a:hover{color:white}a:focus-visible,summary:focus-visible{outline:2px solid var(--bright);outline-offset:4px}
header,main,footer{max-width:780px;margin:auto;padding-inline:26px}
header{padding-top:28px}
.nav{display:flex;justify-content:space-between;gap:14px;align-items:baseline;flex-wrap:wrap;font:12px/1.6 var(--mono)}
.brand{font-weight:700;text-decoration:none;color:var(--bright)}
.navlinks{display:flex;flex-wrap:wrap;gap:8px 16px}
.navlinks a{color:var(--muted);text-decoration:none}
main{padding-top:60px;padding-bottom:48px}
.hero{margin-bottom:24px}
.hero h1{text-align:center}
.hero-audio{max-width:480px;margin:0 auto 20px;text-align:center}.hero-audio audio{display:block;width:100%;max-width:100%}
h1,h2,h3,strong{color:var(--bright)}
h1{font-size:clamp(2.1rem,5vw,3.25rem);font-weight:650;letter-spacing:-.055em;line-height:1.1;margin:0 0 22px;text-wrap:balance}
.lead{font-size:1.2rem;margin:0}
h2{font-size:1.35rem;font-weight:650;letter-spacing:-.025em;margin:40px 0 12px;line-height:1.3;scroll-margin-top:22px}
h3{font-size:1.02rem;font-weight:650;margin:24px 0 10px}
p{margin:0 0 16px}
.math,code,pre{font-family:var(--mono);color:var(--bright)}
.math{font-weight:550;overflow-wrap:anywhere}
ul,ol{padding-left:1.25rem}li{margin:.35em 0}
details{border-bottom:1px solid var(--line);padding:14px 0;margin:0}
summary{cursor:pointer;color:var(--bright);font-weight:600;line-height:1.5}
details[open]>summary{margin-bottom:14px}
details[open] details{margin-left:.9rem}
.reference h2{font-size:1.18rem;margin:20px 0 10px}
#pending-ledger summary{font-size:.91rem;font-weight:550}
#pending-ledger summary .group{font-weight:700;color:var(--bright)}
#pending-proofs,#research{border-top:1px solid var(--line);padding-top:22px}
#pending-ledger>p:first-of-type{color:var(--muted)}
table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:.88rem;margin:16px 0}
th,td{border-bottom:1px solid var(--line);padding:10px 8px;text-align:left;vertical-align:top;overflow-wrap:anywhere}
th{color:var(--muted);font-weight:600}pre{overflow:auto;padding:14px;background:#1e1e1e;line-height:1.5}
footer{border-top:1px solid var(--line);padding-top:18px;padding-bottom:30px;color:var(--muted);font:12px/1.6 var(--mono)}
footer a{color:var(--muted)}
@media(max-width:620px){header,main,footer{padding-inline:20px}header{padding-top:18px}main{padding-top:38px}body{font-size:15px}.nav{gap:8px}.navlinks{width:100%;gap:10px 15px}h1{font-size:clamp(2rem,9vw,2.8rem)}h2{margin-top:32px}td,th{font-size:.78rem;padding:8px 5px}details[open] details{margin-left:.4rem}}
.index-note,.index-foot{color:var(--muted);font-size:.92rem}
#affine-families{margin-top:30px}
#affine-index-title{margin-top:0}
.family{padding:16px 0}
.family>summary{display:grid;grid-template-columns:1fr auto;gap:3px 14px;list-style:none;position:relative;padding-right:22px}
.family>summary::-webkit-details-marker{display:none}
.family>summary::after{content:"+";position:absolute;right:0;top:0;color:var(--muted);font:18px/1.4 var(--mono)}
.family[open]>summary::after{content:"−"}
.family-title{font-size:1.05rem;font-weight:700}
.family-hint{grid-column:1/-1;font-weight:400;font-size:.83rem;color:var(--muted);line-height:1.5}
.family-count{grid-column:2;grid-row:1;font:11px/1.8 var(--mono);color:var(--muted);white-space:nowrap}
.family-body{border-left:1px solid var(--line);padding:0 0 0 16px}
.relation{margin:0 0 10px}.relation dt{color:var(--bright);font-weight:650;font-size:.8rem}
.relation dd{margin:3px 0 14px;font-size:.94rem}
.family-group{padding:10px 0}.leaf{padding:9px 0}
.leaf>summary{font-size:.9rem;font-weight:500}
.leaf-body{font-size:.91rem;overflow-wrap:anywhere}.leaf-body p{margin:0 0 9px}
.secondary{margin-top:32px;border-top:1px solid var(--line)}
.leader-ranks td:not(:first-child),.leader-ranks th:not(:first-child),.leader-families td:last-child,.leader-families th:last-child{text-align:right}
.leader-ranks th:first-child{width:38%}.leader-families th:first-child{width:76%}
.contributor{padding:10px 0}.contributor p{font-size:.88rem}
.hero{margin-bottom:12px}.hero .lead{text-align:center}
main{padding-top:36px}
h2{margin-top:25px}
@media(max-width:620px){.family>summary{grid-template-columns:1fr;gap:3px}.family-count{grid-row:auto;grid-column:1}.family-hint{grid-row:auto}.family-body{padding-left:10px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto}}
"""
ex_at = core.index('<h2 id="example">')
why_at = core.index('<h2 id="why-affine-work-is-faster">')
method_at = core.index('<details class="reference"')
affine_formula = re.search(r'<p>An affine map has the form .*?</p>', core[why_at:], re.S)
assert affine_formula, "Missing visible affine identity"
method_archive = (core[method_at:ex_at] + nest("Worked example · B−A=2", core[ex_at:why_at])
                  + nest("Why affine work is faster", core[why_at:why_at + affine_formula.start()]))
core = core[:method_at] + affine_formula.group(0)
reference_html = method_archive + reference_html
core = core.replace("</h1>\n", "</h1>\n" + '<div class="hero-audio"><audio controls preload="metadata" src="assets/how-affine-geometry-unifies-unsolved-mathematics.mp3" aria-label="How Affine Geometry Unifies Unsolved Mathematics"></audio></div>' + "\n", 1)
page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>""" + html.escape(title) + """</title>
<meta name="description" content=""" + '"' + html.escape(description, quote=True) + '"' + """>
<style>""" + style + """</style></head><body>
<header><nav class="nav" aria-label="Page navigation"><a class="brand" href="./">signal y / observatory</a><div class="navlinks">""" + nav_links + """<a href="https://github.com/signal-y-observatory/affinity-affine-mapper">Repository ↗</a></div></nav></header>
<main>""" + core + affine_index + leaderboard_html + """
<section id="pending-ledger" class="secondary">""" + nest("Proof status and submission receipts", '<p class="index-note">Published audit snapshot. Current external status: <a href="https://lefttosolve.com/a/signal-y-observatory">Left to Solve profile</a>.</p>' + pending_archive + grand_archive) + """</section>
<section id="midpoint-audit">""" + nest("Repository-wide midpoint and proof audit", midpoint_archive) + """</section>
<section aria-labelledby="research"><h2 id="research">Research and method</h2>""" + nest("Working language, transfer examples and reference", reference_html) + """</section></main>
<footer><a href="https://github.com/signal-y-observatory/affinity-affine-mapper/blob/main/README.md">Repository README</a> · <a href="https://github.com/signal-y-observatory/affinity-affine-mapper/blob/main/reports/left-to-solve/PENDING.md">Pending ledger</a><!-- README content: """ + readme_blob[:12] + """ --></footer>
<script>
(function(){
  function reveal(){
    var id=location.hash.slice(1);
    if(!id)return;
    try{id=decodeURIComponent(id)}catch(e){return}
    var target=document.getElementById(id)||document.getElementsByName(id)[0];
    if(!target)return;
    if(target.id==="leaderboard-intake"){var child=target.querySelector("details");if(child)child.open=true}
    for(var el=target;el;el=el.parentElement){if(el.tagName==="DETAILS")el.open=true}
    target.scrollIntoView({block:"start"});
  }
  window.addEventListener("hashchange",reveal);
  window.addEventListener("DOMContentLoaded",reveal);
  document.addEventListener("click",function(e){var link=e.target.closest('a[href^="#"]');if(link&&link.hash===location.hash)reveal()});
})();
</script></body></html>"""
# The regrouping may reorder the original content, but it must not lose any
# source link occurrence (including all Grand Challenge leaves).
from collections import Counter
before_links = Counter(re.findall(r'<a\b[^>]*href="([^"]+)"', rendered + pending + midpoint_grand + midpoint_overview))
after_links = Counter(re.findall(r'<a\b[^>]*href="([^"]+)"', page))
assert not (before_links - after_links), "Missing links: " + str(before_links - after_links)
assert page.count('class="leaf"') == 66
assert page.count('class="family"') == 6
check = Check()
check.feed(page)
assert all(f in check.ids for f in check.fragments), set(check.fragments) - check.ids
assert check.h1 == 1
assert "midpoint-audit" in check.ids and "grand-challenges-by-midpoint" in check.ids
assert check.audio == 1 and check.audio_sources == ["assets/how-affine-geometry-unifies-unsolved-mathematics.mp3"], "Expected the new recording"
assert (root / "docs" / check.audio_sources[0]).is_file(), "Missing audio asset"
out = args.preview or root / "docs"
if args.check:
    assert (out / "index.html").read_bytes() == page.encode("utf-8"), "Pages is stale: regenerate from README.md"
    assert (out / ".nojekyll").is_file(), "Missing Pages .nojekyll"
else:
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (out / ".nojekyll").touch()
print("PAGE VERIFIED:", out / "index.html")
print("README content parity verified; research nested; pending ledger and midpoint records rendered; audio player verified; all local anchors resolve")
