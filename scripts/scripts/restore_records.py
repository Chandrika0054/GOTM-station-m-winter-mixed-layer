"""Return records to the screening after a check of the filter (Step 10).

An AI assistant (Claude) read all 342 titles removed by filter_records.py and
proposed the 17 below for return. Their titles name mixing or water-mass
change in the Nordic Seas, or a one-dimensional or boundary-layer model,
although their abstracts lack the words that the filter looks for.

Usage: python3 restore_records.py <list_csv> <decisions_csv> <short_list_csv>
"""
import sys
import pandas as pd

BACK = [6, 12, 13, 25, 42, 81, 91, 99, 101, 105, 148, 149, 153, 451, 486, 509, 522]
full, decisions, short = (pd.read_csv(f, keep_default_na=False) for f in sys.argv[1:4])
decisions.loc[decisions.number.isin(BACK), "decision"] = "restored"
new = full[full.number.isin(BACK) & ~full.number.isin(short.number)]
short = pd.concat([short, new]).sort_values("number")
decisions.to_csv(sys.argv[2], index=False)
short.to_csv(sys.argv[3], index=False)
print(f"{len(new)} records returned, {(decisions.decision == 'automatic').sum()} stay removed, "
      f"{len(short)} left for you to read")
