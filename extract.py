import sys, os, re, json, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load, behaviours, walk, FIELDS

data, outdir = sys.argv[1], sys.argv[2]
env = load(data)
cats = collections.defaultdict(dict)
other = collections.defaultdict(set)
failed = collections.Counter()
roundtrip_bad = collections.Counter()
SKIP_OTHER = re.compile(r"^m_|PersistentCalls|^onValueChanged")
for obj, cls in behaviours(env):
    try:
        tree = obj.read_typetree()
    except Exception as e:
        failed[(cls, type(e).__name__)] += 1
        continue
    raw = bytes(obj.get_raw_data())
    hit = False
    for _, _, path, text in walk(tree):
        cat = FIELDS.get((cls, path))
        if cat and re.search(r"[A-Za-z]", text):
            hit = True
            cats[cat].setdefault(text, tree.get("m_Name", "") or f"{cls}.{path}")
        elif not cat and not SKIP_OTHER.search(path) and re.search(r"[A-Za-z]{3}", text):
            other[(cls, path)].add(text)
    if hit:
        obj.save_typetree(tree)
        if bytes(obj.get_raw_data()) != raw:
            roundtrip_bad[cls] += 1

os.makedirs(outdir, exist_ok=True)
for cat, d in cats.items():
    rows = list(d.items())
    if cat in ("calls", "emails", "artbook", "entries", "names"):
        rows.sort(key=lambda r: r[1])
    with open(os.path.join(outdir, cat + ".json"), "w", encoding="utf-8") as h:
        json.dump([{"i": i, "from": name, "en": text} for i, (text, name) in enumerate(rows)], h, ensure_ascii=False, indent=0)
    print(cat, len(rows), "strings", sum(len(t.split()) for t, _ in rows), "words")
print("failed", dict(failed))
print("roundtrip different", dict(roundtrip_bad))
for k, v in other.items():
    print("OTHER", k, len(v), [x[:50] for x in list(v)[:5]])
