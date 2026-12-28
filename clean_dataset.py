"""Make a clean list of original photos. Creates clean_list.csv; never edits or deletes photos."""
import csv, hashlib, re
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path("data")
COPY = re.compile(r"(_(b\d+|h))+$")     # endings of edited copies: _b0, _b1, _h
NUMBERED = re.compile(r"^(.*)_(\d+)$")  # name_number

images = sorted(p for p in DATA.rglob("*") if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
edited, odd, by_hash = 0, [], defaultdict(list)
for p in images:
    if COPY.search(p.stem):
        edited += 1
        continue
    m = NUMBERED.match(p.stem)
    if not m:
        odd.append(p.name)
        continue
    group, number = m.group(1), int(m.group(2))
    mudra = re.sub(r"\(\d+\)", "", group.split("_")[-1]).strip()
    by_hash[hashlib.md5(p.read_bytes()).hexdigest()].append((mudra, group, number, p.as_posix()))

runs, clashes, repeats = defaultdict(list), 0, 0
for same in by_hash.values():
    if len({s[0] for s in same}) > 1:   # one photo with two different names
        clashes += 1
        continue
    repeats += len(same) - 1
    mudra, group, number, path = same[0]
    runs[(mudra, group)].append((number, path))

rows = []
for (mudra, group), photos in sorted(runs.items()):
    photos.sort()
    n = len(photos)
    for i, (_, path) in enumerate(photos):
        # neighbouring photos look alike, so keep them together in blocks
        split = "train" if i < n * 0.70 else "val" if i < n * 0.85 else "test"
        rows.append((path, mudra, split))

with open("clean_list.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["path", "mudra", "split"])
    w.writerows(rows)

print("Edited copies skipped:", edited)
print("Repeated photos skipped:", repeats)
print("Photos with conflicting names skipped:", clashes)
print("Unusual file names skipped:", len(odd), odd[:10])
print("Clean photos kept:", len(rows))
counts = Counter(r[1] for r in rows)
print("Mudras found:", len(counts))
for mudra, n in sorted(counts.items()):
    print(f"  {mudra}: {n}")