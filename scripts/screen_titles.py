"""Screen the titles of the Step 10 literature search, one key press per title.

Rules: docs/step10_literature_protocol.md. In doubt a title is kept, because
the abstract is read next. A title that already appeared in the list is marked
as a duplicate (rule E3). Every decision is saved at once, so the screening can
stop at any time and continue later at the same place.

Usage: python3 screen_titles.py <list_csv> <decisions_csv>
"""
import sys, re, pathlib, termios, tty
import pandas as pd

table = pd.read_csv(sys.argv[1], keep_default_na=False)
out = pathlib.Path(sys.argv[2])
done = dict(pd.read_csv(out).values) if out.exists() else {}
KEYS = {"y": "keep", "n": "exclude"}

def press():
    """Wait for one key, without Enter."""
    old = termios.tcgetattr(sys.stdin)
    try:
        tty.setcbreak(sys.stdin)
        return sys.stdin.read(1).lower()
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old)

def save():
    pd.DataFrame(sorted(done.items()), columns=["number", "decision"]).to_csv(out, index=False)

seen = set()
for r in table.itertuples():
    title = re.sub(r"[^a-z0-9]", "", r.title.lower())
    if title and title in seen:
        done[r.number] = "duplicate"
    seen.add(title)
save()

order, i = [n for n in table.number if done.get(n) != "duplicate"], 0
while i < len(order) and order[i] in done:
    i += 1
rows = table.set_index("number")
print("y = keep (one-dimensional ocean model and mixing possible)   n = exclude   b = back   q = stop")
while i < len(order):
    r = rows.loc[order[i]]
    print(f"\n[{i + 1} of {len(order)}]  {r.first_author} ({r.year})  {r.journal}\n  {r.title or '(no title)'}", flush=True)
    key = press()
    while key not in "ynbq" or not key:
        key = press()
    if key == "q":
        break
    if key == "b":
        i = max(i - 1, 0)
        continue
    done[order[i]] = KEYS[key]
    print(f"  -> {KEYS[key]}")
    save()
    i += 1

count = pd.Series(done).value_counts()
print(f"\n{len(table)} records: {count.get('duplicate', 0)} duplicates, {count.get('exclude', 0)} excluded, "
      f"{count.get('keep', 0)} kept, {len(table) - len(done)} left to screen")
