"""Turns en/<category>.json into readable '@@ id' text blocks, in chunks."""
import sys, os, json

src, out, limit = sys.argv[1], sys.argv[2], 24000
os.makedirs(out, exist_ok=True)
for f in sorted(os.listdir(src)):
    rows = json.load(open(os.path.join(src, f), encoding="utf-8"))
    cat = f[:-5]
    chunk, size, n = [], 0, 1
    for r in rows:
        head = f"@@ {r['i']}" + (f" [{r['from']}]" if cat in ("entries", "names", "calls", "emails", "artbook") else "")
        block = head + "\n" + r["en"].replace("\r\n", "\n") + "\n"
        if chunk and size + len(block) > limit:
            open(os.path.join(out, f"{cat}_{n}.txt"), "w", encoding="utf-8").write("".join(chunk))
            chunk, size, n = [], 0, n + 1
        chunk.append(block)
        size += len(block)
    open(os.path.join(out, f"{cat}_{n}.txt"), "w", encoding="utf-8").write("".join(chunk))
    print(cat, n, "chunk(s)", sum(len(r["en"]) for r in rows), "chars")
