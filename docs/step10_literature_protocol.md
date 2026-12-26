# Step 10 literature search: protocol

Fixed on 25 December 2026, before any record was screened.

## Question
Has a published study already combined Station M observations, a comparison of mixing
closures, a grid convergence test and a division of the spread between runs?

## Search strings (fixed in the Step 10 plan of 24 December 2026)
- S1: "Ocean Weather Station M" AND "mixed layer"
- S2: ("Norwegian Sea" OR "Nordic Seas") AND ("one-dimensional" OR "single-column")
  AND "mixed layer"
- S3: (GOTM OR "General Ocean Turbulence Model") AND (closure OR KPP) AND (comparison
  OR intercomparison)
- S4: "mixed layer" AND "vertical mixing" AND ("analysis of variance" OR "variance
  decomposition")
- S5: KPP AND "vertical resolution" AND "single-column"

## Where and how
- OpenAlex, title, abstract and full text: the first 100 records of each string, sorted
  by relevance.
- OpenAlex, citations: all works that cite Li et al. (2019), Damerell et al. (2020),
  Nilsen and Falck (2006) or Van Roekel et al. (2018) and also mention "one-dimensional",
  "single-column" or GOTM.
- Google Scholar: the first 20 records of each string, as a second source.
- The scope and the limit of 100 were set after a trial of the strings on 25 December
  2026: title and abstract alone gave 20 records in total, full text gave 1,741.

## A study is included if A, B and C are true
- A: it uses a one-dimensional (single-column) ocean model.
- B: it analyses the surface mixed layer or its vertical mixing.
- C: at least one of these: Station M or the Nordic Seas; two or more mixing closures
  compared; vertical resolution or numerical error tested; spread between model runs
  divided among factors.

## A record is excluded if one of these is true
- E1: it treats only the atmosphere, a lake, an estuary or biology.
- E2: it is a review comment, a reply, a data set or a report without its own study.
- E3: it is an earlier version of a record already in the list.
- E4: no abstract or full text can be read.

## Screening
One person screens titles first, then abstracts, then full texts. The number of records
is reported at each stage. The result is a structured literature search. It is not a
systematic review, which normally needs two independent reviewers.

## Addendum, 25 December 2026 (after the first searches, before any title was screened)
A check of the strings showed two gaps. Station M has other names in the literature, and
S4 finds mostly biology papers. Two strings are added, for OpenAlex only. The rules above
stay unchanged.
- S6: ("Station Mike" OR "Weather Ship M" OR "Weathership M" OR OWSM OR "OWS M") AND
  "mixed layer" AND ("one-dimensional" OR "single-column" OR GOTM)
- S7: ("single-column" OR "one-dimensional") AND "ocean mixed layer" AND (ANOVA OR
  "variance decomposition" OR "global sensitivity analysis")

## Second addendum, 25 December 2026 (before the title screening)
616 titles are too many for one person to read with care. A script removes clearly
unrelated records first (scripts/filter_records.py). It applies rules A and B as word
searches in title and abstract. A record without an abstract stays if its title has such
a word, or if a search for Station M or the Nordic Seas found it. The report states how
many records the script removed and how many a person excluded, as PRISMA 2020 asks.

Check of the filter, 25 December 2026: an AI assistant (Claude) read all 342 removed
titles and proposed 17 for return. They are back in the list (scripts/restore_records.py),
and 325 records stay removed.

## Third addendum, 25 December 2026 (title stage finished, before the full texts)
The author screened 279 titles and kept 238. An AI assistant (Claude) compared the
exclusions with the rules and proposed three for return (68, 232, 576), so 241 are kept.
188 of these have an abstract. The AI assistant read all 188 and proposed a decision with
a reason for each (data/processed/step10_abstract_decisions.csv): include, unclear or
exclude. "Unclear" means that the abstract cannot settle A, B or C, and the full text
decides. A changed scheme that is tested against another scheme counts as a comparison.
The author checks 20 exclusions drawn at random (scripts/check_abstracts.py). If she
returns any of them, all exclusions are checked again.

## Fourth addendum, 25 December 2026 (result of the check)
The author checked the 20 exclusions, some of them after a discussion with the AI
assistant. She agreed with 17 and returned 3 (147, 465, 514). All 125 exclusions were
therefore checked again by the AI assistant, and four became "unclear" (195, 211, 480,
499). The author looked at her three papers again and agreed to exclude them. Her first
answers stay in data/processed/step10_abstract_check.csv. Result for the 188 abstracts:
31 include, 36 unclear, 121 exclude.

## Fifth addendum, 25 December 2026 (53 papers without an abstract)
The AI assistant looked for the 53 missing abstracts and found abstract text, in some
cases only part of it, for 9. The other 44 were judged by title only. It proposed 24
exclusions with reasons. The author went through this list, kept 15 for the full-text
stage and removed 9 (568, 574, 576, 593, 599, 609, 613, 614, 616). Of these 9, one rests
on abstract text and 8 on the title only. Result: 6 include, 38 unclear, 9 exclude.
Together with the 188 abstracts, 111 papers go to the full-text stage (37 include,
74 unclear).

## Sixth addendum, 25 December 2026 (how the full-text stage is done)
The AI assistant reads the papers that are free to read, partly through automatic
summaries, and reports five facts for each: one-dimensional model, Nordic Seas,
closures compared, grid tested, spread divided. The author decides. The column
"what_was_read" in data/processed/step10_fulltext_decisions.csv shows where only an
abstract or a summary could be read. One study was not found by the searches:
Johannessen and Gade (1984), a one-dimensional model at Station M. It was found through
the text of Nilsen and Falck (2006) and is numbered R1.

## Seventh addendum, 25 December 2026 (change to the full-text stage)
The question asks about Station M, so a paper from another sea cannot answer it. The
full texts are therefore checked only for the Nordic Seas papers and the closest method
studies. The other 78 papers are counted but not read in full, and they are listed in
data/processed/step10_counted_only.csv. No abstract among them combines a closure
comparison, a grid test and a division of the spread. For 22 of them only the title was
available. Two of the 78 (108, 157) treat northern seas, but their abstracts do not
place the ocean model in the Nordic Seas. Five Nordic Seas papers could not be read (69,
98, 573, 582, 584). This change was made after the abstracts had been read.

## Eighth addendum, 25 December 2026 (result of the search)
Karaca and Mueller (1989) was the last open paper. Station M is one of its six weather
ships, so it is included. Apart from carbon and biology models, two studies ran a
one-dimensional model at Station M: Johannessen and Gade (1984) and Karaca and Mueller
(1989). Each used one mixing model. Reffray et al. (2015) and Li et al. (2021) are the
closest method studies. They compare closures and test the grid, but at Station Papa and
other sites, not in the Nordic Seas. No study that could be checked combines Station M,
a closure comparison, a grid test and a division of the spread. Limits: some papers
could be read only as an abstract or a title. Record 586 (Brostrom 2004) mentions
Station M, but only its abstract could be read, and it describes the carbon cycle.
