"""Check a Markdown file against the user's writing rules. Ignores tables, headings, YAML and the References section."""
import re, sys, statistics
BANNED = "however moreover furthermore additionally consequently therefore ultimately generally essentially arguably significant significantly innovative efficient dynamic ensure ensures ensured foster leverage leverages utilize utilise utilizes".split()
LY_OK = {"anomaly", "anomaly-based"}  # technical term with no substitute
text = open(sys.argv[1]).read()
text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
text = text.split("\n## References")[0]
paras, cur = [], []
for line in text.splitlines():
    s = line.strip()
    if not s or s.startswith("#") or s.startswith("|"):
        if cur: paras.append(" ".join(cur)); cur = []
        continue
    cur.append(s)
if cur: paras.append(" ".join(cur))
problems, lens, passive, counts = [], [], 0, []
def sentences(p):
    p = re.sub(r"\bet al\.", "et al", p)
    p = re.sub(r"\b(e\.g|i\.e|vs|No|Vol|pp)\.", r"\1", p)
    p = re.sub(r"(\d)\.(\d)", r"\1<d>\2", p)
    return [x.strip() for x in re.split(r"(?<=[.?!])\s+(?=[A-ZÀ-ÖØ-Þ\u015e\"“(\d])", p) if x.strip()]
nsent = 0
for i, p in enumerate(paras, 1):
    plain = re.sub(r"[*_`]", "", p)
    if ";" in plain: problems.append(f"P{i}: semicolon")
    if "—" in plain: problems.append(f"P{i}: em dash")
    ss = sentences(plain)
    if len(ss) < 10 and not plain.startswith("Table"): problems.append(f"P{i}: only {len(ss)} sentences: {plain[:60]}")
    if len(ss) > 20: problems.append(f"P{i}: {len(ss)} sentences (over 20): {plain[:60]}")
    counts.append(len(ss))
    for s in ss:
        w = len(re.findall(r"[A-Za-z0-9][\w'’%.,/-]*", s.replace("<d>", ".")))
        lens.append(w); nsent += 1
        if w > 25: problems.append(f"P{i}: {w} words: {s[:90]}")
        for word in re.findall(r"[A-Za-z][A-Za-z-]*", s):
            lw = word.lower()
            if lw in BANNED: problems.append(f"P{i}: banned '{word}'")
            if lw.endswith("ly") and lw not in LY_OK and len(lw) > 3: problems.append(f"P{i}: -ly word '{word}'")
        if re.search(r"\b(is|are|was|were|be|been|being)\s+(\w+ed|built|made|drawn|given|shown|taken|written|known|seen|found|held|run|kept|set|sent|told)\b", s): passive += 1
print(f"paragraphs={len(paras)} sentences={nsent} mean_words={statistics.mean(lens):.1f} max={max(lens)} possible_passive={passive} ({100*passive/nsent:.0f}%)")
print("\n".join(problems) if problems else "no rule violations found")
print("sentences per paragraph:", counts)
