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
parser.add_argument("--with-audio", action="store_true", help="Explicitly include configured recording; off by default")
parser.add_argument("--sync-readme", action="store_true", help="Refresh the generated README family index from the proof ledgers")
parser.add_argument("--check", action="store_true", help="Fail if the generated page differs from the committed HTML")
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
source = root / "README.md"
# The six families and primary route of every additional track are shared by
# the repository README and the rendered page.
families = [
    ("coordinate-displacement", "Coordinate change and displacement", "Change the origin or coordinates; keep the directed relationship.", 7),
    ("combinations-generation", "Affine combinations and generation", "Construct from existing points; keep the parent relation.", 3),
    ("projection-fibers", "Projection, fibers and residues", "Change the reading; keep the witness that recovers its source.", 9),
    ("conditional-transport", "Iterated and conditional transport", "Compose admitted steps; keep the intermediate witness.", 11),
    ("incidence-coverage", "Incidence, intersection and coverage", "Change the configuration; keep its actual connections.", 8),
    ("additive-spectral", "Additive relations and spectral counts", "Group sums or spectra; keep the multiplicity and constraints.", 12),
]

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

INDEX_BEGIN = "<!-- BEGIN GENERATED AFFINE INDEX -->"
INDEX_END = "<!-- END GENERATED AFFINE INDEX -->"
PRESENT_BEGIN = "<!-- BEGIN README PRESENTATION -->"
PRESENT_END = "<!-- END README PRESENTATION -->"
CLOSE_BEGIN = "<!-- BEGIN README CLOSE -->"
CLOSE_END = "<!-- END README CLOSE -->"

def replace_block(text, begin, end, content):
    assert text.count(begin) == text.count(end) == 1, (begin, end)
    left, suffix = text.split(begin, 1)
    _, right = suffix.split(end, 1)
    return left + begin + "\n" + content.rstrip() + "\n" + end + right

def remove_block(text, begin, end):
    assert text.count(begin) == text.count(end) == 1, (begin, end)
    left, suffix = text.split(begin, 1)
    _, right = suffix.split(end, 1)
    return left + right

def rebase_md(text, directory):
    def link(m):
        target = m.group(2)
        parts = urlsplit(target)
        if parts.scheme or target.startswith("#"):
            return m.group(0)
        path = posixpath.normpath(posixpath.join(directory, parts.path))
        return "[" + m.group(1) + "](" + path + ("#" + parts.fragment if parts.fragment else "") + ")"
    return re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", link, text)

def raw_groups(text):
    return re.findall(r'<details(?: markdown="1")?>\s*<summary>(.*?)</summary>\s*(.*?)</details>', text, re.S)

def raw_rows(text):
    return [r.strip() for r in re.split(r'(?m)^- ', text) if r.strip()]

def row_label(text):
    match = re.search(r"\[([^\]\n]+)\]\(", text)
    assert match, text[:100]
    return match.group(1).replace("$", "")

def readme_leaf(row, directory):
    label = html.escape(row_label(row), quote=False)
    # The ledger uses an indented Markdown list body. In a disclosure, the
    # same exact body is unindented and the link is rebased to the repo root.
    row = re.sub(r'(?m)^    ', '', row)
    row = row.replace(")]**", ")**")
    return "<details>\n<summary>" + label + "</summary>\n\n" + rebase_md(row, directory) + "\n\n</details>\n"

def make_readme_index():
    grand_dir = "reports/left-to-solve/grand-challenges"
    pending_dir = "reports/left-to-solve"
    groups = raw_groups((root / grand_dir / "MIDPOINTS.md").read_text(encoding="utf-8"))
    assert len(groups) == 6
    pending_groups = raw_groups((root / pending_dir / "PENDING.md").read_text(encoding="utf-8"))
    assert len(pending_groups) == 4
    routed = [[] for _ in families]
    seen = set()
    for _, group in pending_groups:
        for row in raw_rows(group):
            name = row_label(row)
            assert name in pending_routes and name not in seen, name
            seen.add(name)
            routed[pending_routes[name]].append(row)
    assert seen == set(pending_routes)
    overview = (root / "proofs/MIDPOINTS.md").read_text(encoding="utf-8")
    shared = overview.split("## Shared relationships", 1)[1].split("## ", 1)[0]
    shared_rows = [line.strip("|").split(" | ") for line in shared.splitlines() if line.startswith("| ")][2:]
    assert len(shared_rows) == 6
    result = ['<a name="grand-challenge-breakdown"></a>', '<a name="affine-families"></a>', '## The affine families.', '',
        'Research families organize related operations and comparisons. Open a family to see the evidence class, remaining gate and exact proof targets.', '']
    total = 0
    for i, ((slug, name, hint, count), row, group) in enumerate(zip(families, shared_rows, groups)):
        label, rel, gate = (x.strip() for x in row)
        assert label == name and group[0].startswith(name)
        rows = raw_rows(group[1])
        assert len(rows) == count
        total += count
        result += [f'<a name="{slug}"></a>', '<details>',
            f'<summary>{name} · {count} grand · {len(routed[i])} additional</summary>', '',
            hint, '', '**Reusable operations (within their stated scope):** ' + rebase_md(rel, "proofs"), '',
            '**Remaining gate:** ' + rebase_md(gate, "proofs"), '',
            '<details>', f'<summary>Grand Challenges · {count}</summary>', '']
        result += [readme_leaf(entry, grand_dir) for entry in rows]
        result += ['</details>', '', '<details>', f'<summary>Additional tracks · {len(routed[i])}</summary>', '']
        result += [readme_leaf(entry, pending_dir) for entry in routed[i]]
        result += ['</details>', '', '</details>', '']
    assert total == 50 and sum(map(len, routed)) == 16
    result += ['**50 Grand Challenges · 16 additional tracks.** Dated evidence audit: 39 comparison-only citations, 9 root-specific tracks with open gates, 2 external references. These are research placements, not proved transfers, solved roots or guaranteed submissions.', '']
    return "\n".join(result)

readme = source.read_text(encoding="utf-8")
index = make_readme_index()
synced = replace_block(readme, INDEX_BEGIN, INDEX_END, index)
if args.sync_readme:
    assert not args.check, "Choose --sync-readme or --check"
    source.write_text(synced, encoding="utf-8", newline="\n")
    readme = synced
else:
    assert readme == synced, "README affine index is stale: run --sync-readme"
progress_begin = "<!-- BEGIN PROGRESS REPORT -->"
progress_end = "<!-- END PROGRESS REPORT -->"
assert readme.count(progress_begin) == readme.count(progress_end) == 1
progress_body = readme.split(progress_begin, 1)[1].split(progress_end, 1)[0].strip()
readme_core = remove_block(readme, INDEX_BEGIN, INDEX_END)
readme_core = remove_block(readme_core, progress_begin, progress_end)
readme_core = remove_block(readme_core, PRESENT_BEGIN, PRESENT_END)
readme_core = remove_block(readme_core, CLOSE_BEGIN, CLOSE_END)
readme_core = remove_block(readme_core, "<!-- BEGIN README CURRENT STUDY -->", "<!-- END README CURRENT STUDY -->")
readme_core, wrapper_count = re.subn(r"<!-- BEGIN README RESEARCH WRAPPER -->.*?<!-- END README RESEARCH WRAPPER -->", "", readme_core, flags=re.S)
assert wrapper_count == 3, "README research disclosures changed"
title_match = re.match(r"^# ([^\n]+)", readme)
assert title_match, "README must begin with a title"
title = title_match.group(1)
# Use the affine explanation from the README for the search/link description.
description = next((p.replace("$", "").replace("`", "") for p in readme.split("\n\n")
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

_ = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", rewrite_link, readme)
body = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", rewrite_link, readme_core)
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
assert introduction.strip(), "Missing core introduction"
audio_config = root / "docs" / "audio.json"
audio_src = None
audio_markup = ""
if args.with_audio and audio_config.is_file():
    track = json.loads(audio_config.read_text(encoding="utf-8"))
    audio_src = track["src"]
    assert re.fullmatch(r"assets/[a-z0-9-]+[.]mp3", audio_src), "Invalid audio asset"
    assert (root / "docs" / audio_src).is_file(), "Missing audio asset"
    audio_markup = ('<div class="hero-audio"><audio controls preload="metadata" src="'
                    + html.escape(audio_src, quote=True) + '" aria-label="'
                    + html.escape(track["title"], quote=True) + '"></audio></div>')
hero_html = ('<section class="hero" aria-labelledby="' + heading_id + '">' + heading + "\n"
        + lead.replace("<p>", '<p class="lead">', 1) + audio_markup + "</section>\n")
core = hero_html + introduction
# Pages has a concise reading entry. Keep the full README and its exact
# research content intact; only the front-page intro is condensed.
intro_navigation = re.search(r'<p><a href="#working-language">.*?</p>', introduction, re.S)
assert intro_navigation, "Missing introduction navigation"
page_intro = (
    '<p>This is a model of AI reasoning to extract the relational structure of what is immediately present.</p>\n'
    '<p><strong>The website is the mathematics in motion.</strong></p>\n'
    '<p>The past referent <code>A</code> stays fixed. The present referent <code>B</code> moves relative to it. '
    'Lock <code>B − A = r</code> before applying <code>f(x) = Mx + t</code>.</p>\n'
    '<p><strong><code>B − A = r ⇒ f(B) − f(A) = Mr</code></strong></p>\n'
    '<p>Carry relationships with their conditions and witnesses. Lean checks what has been proved; a shared representation alone does not close a problem.</p>\n'
    + intro_navigation.group(0) + '\n'
)
page_hero = hero_html
if audio_src:
    page_hero = hero_html.replace('</audio></div>', '</audio><p class="audio-caption">How Affinity was made, from James’s point of view.</p></div>', 1)
research_ids = ("math-working-language", "proofs-and-examples-by-affine-shape", "left-to-solve")
research_labels = ("Math working language", "Proofs and examples by affine shape", "Left to Solve")
research_parts = []
for part in parts[1:]:
    m = re.match(r'<h2 id="([^"]+)">', part)
    assert m, "Missing README section heading"
    research_parts.append((m.group(1), part))
assert tuple(a for a, _ in research_parts) == research_ids
reference_html = "".join(nest(label, part) for label, (_, part) in zip(research_labels, research_parts))
progress_markup = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", rewrite_link, progress_body)
progress_html = '<section aria-labelledby="progress-report">' + markdown.markdown(progress_markup, extensions=["tables","toc","md_in_html"], output_format="html5") + '</section>'
assert 'id="progress-report"' in progress_html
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
    raw = raw.replace("<details>", '<details markdown="1">').replace(")]**", ")**")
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
        '<dt>Reusable operations (within their stated scope)</dt><dd>' + row[1] + '</dd>'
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
    '<a name="grand-challenge-breakdown"></a><h2 id="affine-index-title">The affine families.</h2>'
    '<p class="index-note">One shared relationship, many original questions. '
    'Open a family to see the evidence class, remaining gate and exact proof targets.</p>'
    + "".join(family_cards) +
    '<p class="index-foot">50 Grand Challenges · 16 additional tracks. Dated evidence audit: 39 comparison-only citations, 9 root-specific tracks with open gates, 2 external references. These are research placements, not proved transfers, solved roots or guaranteed submissions.</p></section>')

# Check the full family index visually represented in README, not only
# the shared source ledgers. Links are normalized to the same URLs.
class LeafParity(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.summary = False
        self.leaves = []
        self.current = None
    def handle_starttag(self, tag, attrs):
        if tag == "details":
            self.depth += 1
            if self.depth == 3:
                self.current = ([], [])
        if tag == "summary" and self.depth == 3:
            self.summary = True
        if tag == "a" and self.depth == 3 and not self.summary:
            href = dict(attrs).get("href")
            if href is not None:
                self.current[1].append(href)
    def handle_endtag(self, tag):
        if tag == "summary" and self.depth == 3:
            self.summary = False
        if tag == "details":
            if self.depth == 3:
                self.leaves.append((" ".join("".join(self.current[0]).split()), self.current[1]))
                self.current = None
            self.depth -= 1
    def handle_data(self, data):
        if self.depth == 3 and not self.summary:
            self.current[0].append(data)

index_markup = re.sub(r"\[([^\]\n]+)\]\(([^)\s]+)\)", rewrite_link, index)
index_markup = markdown.markdown(index_markup.replace("<details>", '<details markdown="1">'),
                                extensions=["tables", "toc", "md_in_html"], output_format="html5")
readme_leaf_check = LeafParity()
readme_leaf_check.feed(index_markup)
page_leaf_check = LeafParity()
page_leaf_check.feed(affine_index)
assert len(readme_leaf_check.leaves) == len(page_leaf_check.leaves) == 66
for number, (left, right) in enumerate(zip(readme_leaf_check.leaves, page_leaf_check.leaves), 1):
    assert left == right, ("README/Pages leaf divergence", number, left, right)


# Enrich the 50 grand roots only; preserve original exact leaf bodies and
# all 16 supplementary tracks verbatim.
lesson_rows = json.loads((root / "tools/grand-learning.json").read_text(encoding="utf-8"))
lessons = {row[0]: row[1:] for row in lesson_rows}
assert len(lessons) == len(lesson_rows) == 50
seen_lessons = set()
def enrich_lesson(match):
    label = html.unescape(match.group(1))
    if label not in lessons:
        return match.group(0)
    assert label not in seen_lessons, label
    seen_lessons.add(label)
    outside, mathematics, lock, *sources = lessons[label]
    block = ('<article class="grand-lesson" aria-label="Grand Challenge lesson">'
             '<p><span class="step">01 · Outside view / historical motivation</span>' + html.escape(outside) + '</p>'
             '<p class="entry-math"><span class="step">02 · Enter the mathematics</span>' + html.escape(mathematics) + '</p>'
             '<p class="lock"><span class="step">03 · Lock the relation</span>' + html.escape(lock) + '</p>')
    if sources:
        block += '<p class="source"><a href="' + html.escape(sources[0], quote=True) + '">Historical or mathematical source ↗</a></p>'
    block += '</article><p class="return-label">04 · Return: original statement, checked work and remaining gate</p>'
    return match.group(0)[:-len('<div class="leaf-body">')] + block + '<div class="leaf-body">'
learning_index = re.sub(r'<details class="leaf"><summary>(.*?)</summary><div class="leaf-body">', enrich_lesson, affine_index, flags=re.S)
assert seen_lessons == set(lessons), ("Missing lessons", set(lessons)-seen_lessons)
assert learning_index.count('class="grand-lesson"') == 50
assert re.sub(r'<article class="grand-lesson"[^>]*>.*?</article><p class="return-label">.*?</p>', "", learning_index, flags=re.S) == affine_index, "Original research leaf body changed"
learning_intro = (root / "tools/grand-learning-intro.html").read_text(encoding="utf-8")
learning_index = learning_index.replace('The affine families.</h2>', 'The Grand Challenges by research relation.</h2>', 1)
learning_index = learning_index.replace('Research families organize related operations and comparisons. Open a family to see the evidence class, remaining gate and exact proof targets.', 'Open a family, then a problem. Each lesson moves from the human and historical question into dense mathematics, locks the exact condition and returns to the original statement, evidence class and proof frontier.', 1)

nav_links = ('<a href="#grand-study">Learn</a><a href="#affine-families">Grand Challenges</a>'
             '<a href="#math-working-language">Language</a><a href="#research-record">Research archive</a>')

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
.hero-audio{max-width:480px;margin:16px auto 0;text-align:center}.hero-audio audio{display:block;width:100%;max-width:100%}
.hero{margin-bottom:24px;text-align:center}.hero .lead{font-size:1.16rem;line-height:1.55;margin:0 auto 18px;max-width:38rem}.hero p:not(.lead){max-width:38rem;margin:0 auto 12px;line-height:1.58}.hero code{font-weight:600;white-space:nowrap}.hero strong>code{font-size:1.08em}.hero p:last-child{margin-bottom:0}
main{padding-top:36px}
h2{margin-top:25px}
@media(max-width:620px){main{padding-top:24px}.hero{margin-bottom:22px}.hero .lead{font-size:1.04rem;margin-bottom:12px}.hero p:not(.lead){font-size:.94rem;line-height:1.52}.navlinks{gap:6px 12px}.family>summary{grid-template-columns:1fr;gap:3px}.family-count{grid-row:auto;grid-column:1}.family-hint{grid-row:auto}.family-body{padding-left:10px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto}}
"""
style += (root / "tools/grand-learning.css").read_text(encoding="utf-8")
description = "Affinity: This is a model of AI reasoning to extract the relational structure of what is immediately present."
page = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>""" + html.escape(title) + """</title>
<meta name="description" content=""" + '"' + html.escape(description, quote=True) + '"' + """>
<style>""" + style + """</style></head><body>
<header><nav class="nav" aria-label="Page navigation"><a class="brand" href="./">signal y / observatory</a><div class="navlinks">""" + nav_links + """<a href="https://github.com/signal-y-observatory/affinity-affine-mapper">Repository ↗</a></div></nav></header>
<main>""" + page_hero + page_intro + learning_intro + learning_index + """
<section id="research-record" aria-labelledby="research-record-title"><h2 id="research-record-title">Research archive</h2><p>These dated records distinguish formal checks, reviews and remaining obligations. The learning material above does not turn an open conjecture into an established theorem.</p><details><summary>Progress report and historical status snapshot</summary>""" + progress_html + """</details>
<section id="pending-ledger" class="secondary">""" + nest("Proof status and submission receipts", '<p class="index-note">Published audit snapshot. Current external status: <a href="https://lefttosolve.com/a/signal-y-observatory">Left to Solve profile</a>.</p>' + pending_archive + grand_archive) + """</section>
<section id="midpoint-audit">""" + nest("Repository-wide midpoint and proof audit", midpoint_archive) + """</section>
<section aria-labelledby="research"><h2 id="research">Research and method</h2>""" + nest("Working language, proofs and Left to Solve", reference_html) + """</section></section></main>
<footer><a href="https://github.com/signal-y-observatory/affinity-affine-mapper/blob/main/README.md">Repository README</a> · <a href="https://github.com/signal-y-observatory/affinity-affine-mapper/blob/main/reports/left-to-solve/PENDING.md">Pending ledger</a><!-- README content: """ + readme_blob[:12] + """ --></footer>
<script>
(function(){
  function reveal(){
    var id=location.hash.slice(1);
    if(!id)return;
    try{id=decodeURIComponent(id)}catch(e){return}
    var target=document.getElementById(id)||document.getElementsByName(id)[0];
    if(!target)return;
    for(var el=target;el;el=el.parentElement){if(el.tagName==="DETAILS")el.open=true}
    target.scrollIntoView({block:"start"});
  }
  window.addEventListener("hashchange",reveal);
  window.addEventListener("DOMContentLoaded",reveal);
  document.addEventListener("click",function(e){var link=e.target.closest('a[href^="#"]');if(link&&link.hash===location.hash)reveal()});
})();
</script></body></html>"""
# The README content and complete proof ledgers retain every source link.
from collections import Counter
before_links = Counter(re.findall(r'<a\b[^>]*href="([^"]+)"', core + progress_html + reference_html + pending + midpoint_grand + midpoint_overview))
after_links = Counter(re.findall(r'<a\b[^>]*href="([^"]+)"', page))
assert not (before_links - after_links), "Missing links: " + str(before_links - after_links)
assert page.count('class="leaf"') == 66
assert page.count('class="family"') == 6
assert page.count('class="grand-lesson"') == 50
assert page.index('id="grand-study"') < page.index('id="research-record"')
check = Check()
check.feed(page)
assert all(f in check.ids for f in check.fragments), set(check.fragments) - check.ids
assert check.h1 == 1
assert "midpoint-audit" in check.ids and "grand-challenges-by-midpoint" in check.ids
assert check.audio == (1 if audio_src else 0) and check.audio_sources == ([audio_src] if audio_src else []), "Audio configuration differs from page"
assert "leaderboard-intake" not in page and "Top 10" not in page and "top 10" not in page, "Leaderboard display must be absent"
out = args.preview or root / "docs"
if args.check:
    assert (out / "index.html").read_bytes() == page.encode("utf-8"), "Pages is stale: regenerate from README.md"
    assert (out / ".nojekyll").is_file(), "Missing Pages .nojekyll"
else:
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8", newline="\n")
    (out / ".nojekyll").touch()
print("PAGE VERIFIED:", out / "index.html")
print("README research parity verified: 66 exact track bodies and links, six affine families, three research sections; concise Pages intro, audio configuration and local anchors verified")
