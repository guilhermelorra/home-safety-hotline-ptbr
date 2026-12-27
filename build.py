"""Builds translated asset files into build/ from the pristine copy in original/.

Usage: python build.py            (never touches the game folder)
Needs: UnityPy, TypeTreeGeneratorAPI, fonttools
"""
import collections, io, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import load, behaviours, walk, FIELDS, ASSET_RE  # noqa: E402

SRC = os.path.join(HERE, "original", "Home Safety Hotline_Data")
OUT = os.path.join(HERE, "build", "Home Safety Hotline_Data")
TAG = re.compile(r"</?(?:b|B|i|br|color|size|align|role)(?:=[^>]*)?>")
errors = []


def read_blocks(cat):
    d = {}
    for f in sorted(os.listdir(os.path.join(HERE, "pt"))):
        if not re.fullmatch(cat + r"_\d+\.txt", f):
            continue
        cur, buf = None, []
        for line in open(os.path.join(HERE, "pt", f), encoding="utf-8").read().split("\n") + ["@@ -1"]:
            m = re.fullmatch(r"@@ (-?\d+)", line)
            if m:
                if cur is not None:
                    if cur in d:
                        errors.append(f"{cat} {cur}: duplicated block")
                    d[cur] = "\n".join(buf)
                cur, buf = int(m.group(1)), []
            else:
                buf.append(line)
    d.pop(-1, None)
    return d


def fit(en, pt):
    """Keeps the original's outer whitespace and newline style."""
    lead = en[: len(en) - len(en.lstrip())]
    tail = en[len(en.rstrip()):]
    body = pt.strip()
    if "\r\n" in en:
        body = body.replace("\n", "\r\n")
    return lead + body + tail


maps = {}
all_pt = []
for cat in sorted(set(FIELDS.values())):
    rows = json.load(open(os.path.join(HERE, "en", cat + ".json"), encoding="utf-8"))
    pt = read_blocks(cat)
    extra = set(pt) - {r["i"] for r in rows}
    if extra:
        errors.append(f"{cat}: unknown ids {sorted(extra)}")
    maps[cat] = {}
    for r in rows:
        en = r["en"]
        if r["i"] not in pt:
            keep = cat == "callers" or "Lorem ipsum" in en
            if not keep:
                errors.append(f"{cat} {r['i']}: missing translation: {en[:60]!r}")
            continue
        new = fit(en, pt[r["i"]])
        if not new.strip():
            errors.append(f"{cat} {r['i']}: empty translation")
        a = collections.Counter(t.lower() for t in TAG.findall(en))
        b = collections.Counter(t.lower() for t in TAG.findall(new))
        if a != b:
            errors.append(f"{cat} {r['i']}: tags differ {dict(a - b)} / {dict(b - a)}")
        maps[cat][en] = new
        all_pt.append(new)

# The game matches the dropdown choice by name, so names must stay unique.
dupes = [n for n, c in collections.Counter(maps["names"].values()).items() if c > 1]
if dupes:
    errors.append(f"duplicated creature names: {dupes}")

if errors:
    print("\n".join(errors))
    sys.exit(1)

env = load(SRC)
changed = collections.Counter()
touched = {}
for obj, cls in behaviours(env):
    tree = obj.read_typetree()
    hit = False
    for holder, key, path, text in walk(tree):
        cat = FIELDS.get((cls, path))
        if cat and text in maps[cat] and maps[cat][text] != text:
            holder[key] = maps[cat][text]
            changed[cat] += 1
            hit = True
    if hit:
        obj.save_typetree(tree)
        touched[obj.assets_file.name] = obj.assets_file

# Every character must exist in the game's embedded fonts.
from fontTools.ttLib import TTFont  # noqa: E402

chars = {c for s in all_pt for c in s if c not in "\r\n\t"}
for obj in env.objects:
    if obj.type.name == "Font":
        font = obj.read()
        if font.m_FontData:
            cmap = TTFont(io.BytesIO(bytes(b & 0xFF for b in font.m_FontData))).getBestCmap()
            missing = "".join(sorted(c for c in chars if ord(c) not in cmap))
            if missing:
                print("WARNING font", font.m_Name, "lacks:", ascii(missing))

shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(OUT)
for name, sf in sorted(touched.items()):
    with open(os.path.join(OUT, name), "wb") as h:
        h.write(sf.save())
    print("wrote", name)
print("strings replaced:", dict(changed))

# Re-read the result: same objects, everything parses, new text present.
check = os.path.join(HERE, "build", "_check")
shutil.rmtree(check, ignore_errors=True)
shutil.copytree(SRC, check)
for name in touched:
    shutil.copy2(os.path.join(OUT, name), os.path.join(check, name))


def census(folder):
    e = load(folder)
    objs = collections.Counter((o.assets_file.name, o.path_id, o.type.name) for o in e.objects
                               if ASSET_RE.fullmatch(o.assets_file.name))
    strings = collections.Counter()
    for o, cls in behaviours(e):
        for _, _, path, text in walk(o.read_typetree()):
            if (cls, path) in FIELDS:
                strings[(FIELDS[(cls, path)], text)] += 1
    return objs, strings


a_objs, _ = census(SRC)
b_objs, b_strings = census(check)
if a_objs != b_objs:
    sys.exit("FAIL: object list changed")
left = [(c, t[:50]) for (c, t) in b_strings if t in maps[c] and maps[c][t] != t and t not in maps[c].values()]
missing = [(c, t[:50]) for c, m in maps.items() for t in m.values() if (c, t) not in b_strings]
shutil.rmtree(check, ignore_errors=True)
print("objects:", sum(a_objs.values()), "identical list")
print("english left:", len(left), left[:5])
print("translations not found in output:", len(missing), missing[:5])
if left or missing:
    sys.exit(1)
print("BUILD OK")
