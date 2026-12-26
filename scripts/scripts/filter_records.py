"""Remove clearly unrelated records before the screening (Step 10).

Second addendum of docs/step10_literature_protocol.md. The script reads the
abstracts from OpenAlex and applies rules A and B as word searches:
  with an abstract     kept if title or abstract has a model word and a mixing word
  without an abstract  kept if the title has such a word, or if a Station M or
                       Nordic Seas search found the record
Repeated titles are removed (rule E3). Every decision is written to a table.

Usage: python3 filter_records.py <list_csv> <decisions_csv> <abstracts_csv> <short_list_csv>
"""
import sys, re, time, pathlib
import requests
import pandas as pd

MODEL = re.compile(r"one dimensional|single column|\b1 ?d\b|\bgotm\b|\bkpp\b|k profile|closure|column model|"
                   r"parameteri|mixing scheme|mixed layer model|turbulence model|large eddy")
MIXING = re.compile(r"mixed layer|mixing|turbulen|convecti|entrainment|boundary layer")
REGION = {"S1", "S2", "S6", "G1", "G2", "C3"}          # searches for Station M or the Nordic Seas

table = pd.read_csv(sys.argv[1], keep_default_na=False)
key_file = pathlib.Path("~/.openalex_key").expanduser()
headers = {"Authorization": f"Bearer {key_file.read_text().strip()}"} if key_file.exists() else {}
ids = [link.rsplit("/", 1)[-1] for link in table.openalex if link]
abstracts = {}
for i in range(0, len(ids), 50):
    reply = requests.get("https://api.openalex.org/works", headers=headers, timeout=60, params={
        "filter": "openalex:" + "|".join(ids[i:i + 50]), "per_page": 100, "select": "id,abstract_inverted_index"})
    if not reply.ok:
        sys.exit(f"failed: HTTP {reply.status_code} {reply.text[:300]}")
    for w in reply.json()["results"]:
        words = [(k, word) for word, places in (w["abstract_inverted_index"] or {}).items() for k in places]
        abstracts[w["id"]] = " ".join(word for _, word in sorted(words))
    print(f"abstracts read: {min(i + 50, len(ids))} of {len(ids)}", flush=True)
    time.sleep(1)

seen, decisions = set(), []
for r in table.itertuples():
    short = re.sub(r"[^a-z0-9]", "", r.title.lower())
    abstract = abstracts.get(r.openalex, "")
    text = re.sub(r"[-\u2010-\u2015\s]+", " ", f"{r.title} {abstract}".lower())
    if short and short in seen:
        decision = "duplicate"
    elif abstract:
        decision = "screen" if MODEL.search(text) and MIXING.search(text) else "automatic"
    else:
        near = bool(REGION & set(r.found_by.split()))
        decision = "screen" if MODEL.search(text) or MIXING.search(text) or near else "automatic"
    seen.add(short)
    decisions.append(decision)

table["decision"], table["has_abstract"] = decisions, [bool(abstracts.get(x)) for x in table.openalex]
table[["number", "decision", "has_abstract", "title"]].to_csv(sys.argv[2], index=False)
table[["number"]].assign(abstract=[abstracts.get(x, "") for x in table.openalex]).to_csv(sys.argv[3], index=False)
keep = table[table.decision == "screen"].drop(columns=["decision", "has_abstract"])
keep.to_csv(sys.argv[4], index=False)
n = table.decision.value_counts()
print(f"\n{len(table)} records: {n.get('duplicate', 0)} duplicates, {n.get('automatic', 0)} removed by the "
      f"filter, {len(keep)} left for you to read")
