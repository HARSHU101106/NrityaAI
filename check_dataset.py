"""Look inside the mudra dataset. It only reads files; it changes nothing."""
import hashlib
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path("data")  # the folder where you unzipped the Kaggle file
TYPES = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}

images = [p for p in DATA.rglob("*") if p.suffix.lower() in TYPES]
print("Total images:", len(images))
if not images:
    raise SystemExit("No images found. Check that you unzipped into the 'data' folder.")

counts = Counter(p.parent.relative_to(DATA).as_posix() for p in images)
print("\nImages in each folder:")
for folder, n in sorted(counts.items()):
    print(f"  {folder}: {n}")

print("\n15 example file names:")
for p in sorted(images)[:15]:
    print("  ", p.relative_to(DATA).as_posix())

# Find identical files that sit in both train and val
seen = defaultdict(set)
for p in images:
    parts = {x.lower() for x in p.relative_to(DATA).parts}
    split = "train" if "train" in parts else "val" if "val" in parts else "other"
    seen[hashlib.md5(p.read_bytes()).hexdigest()].add(split)
leaks = sum(1 for s in seen.values() if {"train", "val"} <= s)
print("\nExact copies present in BOTH train and val:", leaks)

for y in DATA.rglob("*.yaml"):
    print(f"\n--- {y.name} ---")
    print(y.read_text(encoding="utf-8", errors="replace"))