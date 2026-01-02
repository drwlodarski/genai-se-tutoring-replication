import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # replication package root
INPUT = ROOT / "2-data" / "ratings" / "ratings_tidy.csv"
OUTDIR = ROOT / "4-analysis" / "outputs"
OUTDIR.mkdir(parents=True, exist_ok=True)

DIMENSIONS = ["accuracy", "relevance", "pedagogical_value", "cognitive_load", "supportiveness"]

df = pd.read_csv(INPUT)

def summarize(frame: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for dim in DIMENSIONS:
        s = frame[dim].dropna()
        dist = s.value_counts().reindex([0,1,2,3], fill_value=0)
        rows.append({
            "dimension": dim,
            "n": int(s.shape[0]),
            "mean": float(s.mean()),
            "sd": float(s.std(ddof=1)) if s.shape[0] > 1 else 0.0,
            "count_0": int(dist.loc[0]),
            "count_1": int(dist.loc[1]),
            "count_2": int(dist.loc[2]),
            "count_3": int(dist.loc[3]),
        })
    return pd.DataFrame(rows)

overall = summarize(df)
overall.to_csv(OUTDIR / "summary_overall.csv", index=False)

by_session = []
for session, g in df.groupby("session"):
    summ = summarize(g)
    summ.insert(0, "session", session)
    by_session.append(summ)
pd.concat(by_session, ignore_index=True).to_csv(OUTDIR / "summary_by_session.csv", index=False)

print("Wrote:", (OUTDIR / "summary_overall.csv").as_posix(), "and", (OUTDIR / "summary_by_session.csv").as_posix())
