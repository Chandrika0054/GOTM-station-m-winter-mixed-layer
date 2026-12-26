"""Check a random sample of the abstracts that were proposed for exclusion.

Shows 20 abstracts and asks one yes or no question about each. "No" agrees with
the proposed exclusion and "yes" returns the paper. The sample is the same in
every run, and each answer is saved at once.

Usage: python3 check_abstracts.py <decisions_csv> <abstracts_csv> <check_csv>
"""
import sys, pathlib, textwrap
import pandas as pd

QUESTION = {
    "A": "Does this study use a one-dimensional ocean model?",
    "B": "Is the ocean mixed layer the main topic?",
    "C": "Does it study the Nordic Seas, compare closures, test the grid or divide the spread?",
    "E1": "Is this study about mixing in the open sea?",
}
table = pd.read_csv(sys.argv[1], keep_default_na=False)
abstracts = pd.read_csv(sys.argv[2], keep_default_na=False).set_index("number").abstract
out = pathlib.Path(sys.argv[3])
done = dict(pd.read_csv(out).values) if out.exists() else {}
sample = table[table.decision == "exclude"].sample(20, random_state=2026)

for i, r in enumerate(sample.itertuples(), 1):
    if r.number in done:
        continue
    print(f"\n{'=' * 80}\n[{i} of 20]  {r.author} ({r.year})\n{textwrap.fill(r.title, 80)}\n")
    print(textwrap.fill(" ".join(abstracts[r.number].split()), 80))
    print(f"\nQUESTION: {QUESTION[r.rule]}")
    key = ""
    while key not in ("y", "n", "q"):
        key = input("y = yes, n = no, q = stop, then Enter: ").strip().lower()
    if key == "q":
        break
    done[r.number] = {"n": "agree", "y": "return"}[key]
    pd.DataFrame(sorted(done.items()), columns=["number", "check"]).to_csv(out, index=False)

answers = list(done.values())
print(f"\n{len(done)} of 20 checked: {answers.count('agree')} no, {answers.count('return')} yes")
