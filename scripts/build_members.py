#!/usr/bin/env python3
"""Build the data shown on the Members page from members_data.yml,
papers.yml and talks.yml. Runs automatically before each `quarto render`
(see pre-render in _quarto.yml). Only the Python standard library is used.
Output goes to generated/ (not to edit by hand)."""
import json, os, re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(name):
    """Minimal reader for our flat YAML lists: '- key: "value"' records."""
    items, cur = [], None
    for raw in open(os.path.join(ROOT, name), encoding="utf-8"):
        line = raw.split(" #", 1)[0].rstrip() if ' #' in raw and '"' not in raw.split(' #', 1)[1] else raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r'^(- |  )(\w+):\s*(.*)$', line)
        if not m:
            continue
        if m.group(1) == "- ":
            cur = {}
            items.append(cur)
        val = m.group(3).strip()
        if len(val) >= 2 and val[0] == val[-1] == '"':
            val = val[1:-1]
        cur[m.group(2)] = val
    return items

members = load("members_data.yml")
papers = load("papers.yml")
talks = load("talks.yml")

def authors_of(p):
    return [a.strip() for a in p.get("authors", "").split(",") if a.strip()]

surnames = [m["surname"] for m in members]
out = []
for m in members:
    s = m["surname"]
    mine = [p for p in papers if any(a.endswith(s) for a in authors_of(p))]
    my_talks = [t for t in talks if t.get("speaker", "").endswith(s)]
    rec = dict(m)
    rec["n_papers"] = len(mine)
    rec["n_talks"] = len(my_talks)
    if my_talks:
        rec["talk_title"] = my_talks[0]["title"]
        rec["talk_event"] = my_talks[0].get("event", "")
        rec["talk_url"] = my_talks[0].get("url", "")
    out.append(rec)

phd = load("phd_students.yml")

sections = Counter(m["section"] for m in members)
summary = [{
    "n_members": len(members),
    "n_phd": len(phd),
    "n_sections": len(sections),
    "sections": " · ".join(f"{k.replace('INFN ', '')} ({v})" for k, v in sections.most_common()),
    "n_papers": len(papers),
    "n_talks": len(talks),
    "years": f"{min(int(p['year']) for p in papers)}–{max(int(p['year']) for p in papers)}",
}]

os.makedirs(os.path.join(ROOT, "generated"), exist_ok=True)
def dump(records):
    lines = []
    for r in records:
        first = True
        for k, v in r.items():
            val = v if isinstance(v, (int, float)) else json.dumps(str(v), ensure_ascii=False)
            lines.append(("- " if first else "  ") + f"{k}: {val}")
            first = False
    return "\n".join(lines) + "\n"

for name, data in [("members.yml", out), ("summary.yml", summary)]:
    with open(os.path.join(ROOT, "generated", name), "w", encoding="utf-8") as f:
        f.write(dump(data))
print(f"Members page data: {len(out)} members, {len(phd)} PhD students")
