"""Run the OpenAlex part of the Step 10 literature search.

Follows docs/step10_literature_protocol.md: seven search strings in title,
abstract and full text (first 100 records each, by relevance), and the works
that cite four key papers and mention a one-dimensional model. Writes a log
with the date and the number of records, and one table without duplicates.

Usage: python3 literature_search.py <log_csv> <records_csv>
"""
import sys, re, time, datetime, pathlib
import requests
import pandas as pd

URL = "https://api.openalex.org/works"
FIELDS = "id,doi,title,publication_year,type,authorships,primary_location"
STRINGS = {
    "S1": '"Ocean Weather Station M" AND "mixed layer"',
    "S2": '("Norwegian Sea" OR "Nordic Seas") AND ("one-dimensional" OR "single-column") AND "mixed layer"',
    "S3": '(GOTM OR "General Ocean Turbulence Model") AND (closure OR KPP) AND (comparison OR intercomparison)',
    "S4": '"mixed layer" AND "vertical mixing" AND ("analysis of variance" OR "variance decomposition")',
    "S5": 'KPP AND "vertical resolution" AND "single-column"',
    "S6": '("Station Mike" OR "Weather Ship M" OR "Weathership M" OR OWSM OR "OWS M") AND "mixed layer"'
          ' AND ("one-dimensional" OR "single-column" OR GOTM)',
    "S7": '("single-column" OR "one-dimensional") AND "ocean mixed layer"'
          ' AND (ANOVA OR "variance decomposition" OR "global sensitivity analysis")'}
CITED = {"C1": ("Li et al. (2019)", "W2982705197"), "C2": ("Damerell et al. (2020)", "W3023791598"),
         "C3": ("Nilsen and Falck (2006)", "W2166444644"), "C4": ("Van Roekel et al. (2018)", "W2762434641")}
MODEL = '("one-dimensional" OR "single-column" OR GOTM)'

searches = [(k, s, {"search": s}) for k, s in STRINGS.items()]
searches += [(k, f"cites {name} AND {MODEL}", {"search": MODEL, "filter": f"cites:{work}"})
             for k, (name, work) in CITED.items()]

key_file = pathlib.Path("~/.openalex_key").expanduser()   # optional free key, never in the repository
HEADERS = {"Authorization": f"Bearer {key_file.read_text().strip()}"} if key_file.exists() else {}

def ask(key, query):
    """Send one search; if the server is busy, wait as long as it asks and try again."""
    for attempt in range(15):
        reply = requests.get(URL, params={**query, "per_page": 100, "select": FIELDS}, headers=HEADERS, timeout=60)
        if reply.ok:
            return reply.json()
        wait = re.search(r"retry in (\d+)s", reply.text, re.I)
        if reply.status_code != 429 or not wait or int(wait.group(1)) > 300:
            break
        print(f"{key}: server busy, waiting {int(wait.group(1)) + 5} s", flush=True)
        time.sleep(int(wait.group(1)) + 5)
    sys.exit(f"{key} failed: HTTP {reply.status_code} {reply.text[:300]}")

log, found = [], {}
for key, text, query in searches:
    data = ask(key, query)
    print(f"{key}: done", flush=True)
    for w in data["results"]:
        source = (w.get("primary_location") or {}).get("source") or {}
        authors = [a["author"]["display_name"] for a in w.get("authorships") or []]
        row = found.setdefault(w["id"], {
            "found_by": [], "year": w["publication_year"], "first_author": authors[0] if authors else "",
            "title": " ".join((w["title"] or "").split()), "journal": source.get("display_name") or "",
            "type": w["type"], "doi": w["doi"] or "", "openalex": w["id"]})
        row["found_by"].append(key)
    log.append({"date": datetime.date.today(), "database": "OpenAlex", "search": key,
                "records_found": data["meta"]["count"], "records_kept": len(data["results"]), "text": text})
    time.sleep(3)

log, records = pd.DataFrame(log), pd.DataFrame(found.values())
records["found_by"] = records["found_by"].str.join(" ")
log.to_csv(sys.argv[1], index=False)
records.to_csv(sys.argv[2], index=False)
print(log.drop(columns="text").to_string(index=False))
print(f"\nrecords kept: {log.records_kept.sum()}   without duplicates: {len(records)}")
