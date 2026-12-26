"""Add the Google Scholar records to the OpenAlex list (Step 10).

Records are matched by title, without capitals, spaces and punctuation. A
record found in both databases stays in the list once, and found_by names every
search that found it (S and C: OpenAlex; G1 to G5: strings S1 to S5 in Google
Scholar). Running the script again gives the same result.

Usage: python3 merge_records.py <log_csv> <openalex_csv> <scholar_csv> <list_csv>
"""
import sys, re, datetime
import pandas as pd

SCHOLAR = {  # number of results that Google Scholar reports (approximate) and the string as typed
    "G1": (100, '"Ocean Weather Station M" "mixed layer"'),
    "G2": (1270, '"Norwegian Sea" OR "Nordic Seas" "one-dimensional" OR "single-column" "mixed layer"'),
    "G3": (1160, 'GOTM OR "General Ocean Turbulence Model" closure OR KPP comparison OR intercomparison'),
    "G4": (1230, '"mixed layer" "vertical mixing" "analysis of variance" OR "variance decomposition"'),
    "G5": (96, 'KPP "vertical resolution" "single-column"')}

def simple(title):
    """Small letters and digits only."""
    return re.sub(r"[^a-z0-9]", "", str(title).lower().replace("\u00f8", "o"))

records = pd.read_csv(sys.argv[2], keep_default_na=False).to_dict("records")
scholar = pd.read_csv(sys.argv[3], keep_default_na=False)
start, titles = len(records), [simple(r["title"]) for r in records]
for s in scholar.itertuples():
    key = simple(s.title)
    cut = s.title.endswith("...")                      # Google Scholar shortens long titles
    match = [i for i, t in enumerate(titles) if t == key or (cut and t.startswith(key))]
    if match:
        found = records[match[0]]
        if s.found_by not in found["found_by"].split():
            found["found_by"] += " " + s.found_by
    else:
        records.append({"found_by": s.found_by, "year": s.year, "first_author": s.first_author, "title": s.title})
        titles.append(key)

table = pd.DataFrame(records).fillna("")
table.insert(0, "number", range(1, len(table) + 1))
table.to_csv(sys.argv[4], index=False)

log = pd.read_csv(sys.argv[1])
log = log[log.database != "Google Scholar"]
new = pd.DataFrame([{"date": datetime.date(2026, 12, 25), "database": "Google Scholar", "search": g,
                     "records_found": n, "records_kept": (scholar.found_by == g).sum(), "text": text}
                    for g, (n, text) in SCHOLAR.items()])
log = pd.concat([log, new], ignore_index=True)
log.to_csv(sys.argv[1], index=False)
print(log.drop(columns="text").to_string(index=False))
print(f"\nrecords kept: {log.records_kept.sum()}   OpenAlex list: {start}   "
      f"new from Google Scholar: {len(table) - start}   list to screen: {len(table)}")
