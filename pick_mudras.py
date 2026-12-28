"""Pick the mudras for the first model. Reads clean_list.csv and writes model_list.csv."""
import csv
from collections import Counter
from pathlib import Path

CHOSEN = ["Alapadmam", "Aralam", "Ardhachandran", "Ardhapathaka", "Bramaram",
          "Chandrakala", "Chaturam", "Hamsapaksha", "Hamsasyam", "Kangulam"]

with open("clean_list.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

for r in rows:  # remove the invisible character hiding in one mudra name
    r["mudra"] = r["mudra"].replace("\u200b", "").strip()

kept = [r for r in rows if r["mudra"] in CHOSEN]
with open("model_list.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["path", "mudra", "split"])
    w.writeheader()
    w.writerows(kept)

counts = Counter((r["mudra"], r["split"]) for r in kept)
print(f"{'mudra':16}{'train':>7}{'val':>6}{'test':>6}")
for m in CHOSEN:
    print(f"{m:16}{counts[m, 'train']:>7}{counts[m, 'val']:>6}{counts[m, 'test']:>6}")
print("Photos in model_list.csv:", len(kept))

tri = [p for p in Path("data").rglob("*") if p.is_file() and "tripat" in p.name.lower()]
print("\nFiles with 'Tripat' in the name:", len(tri))
for p in tri[:5]:
    print("  ", p.name)