# Reproduce results

This document describes how to reproduce the main descriptive summaries reported from the scored sample of prompt–answer pairs using the provided tidy ratings file.

## Inputs
- `2-data/ratings/ratings_tidy.csv`

## Option A: Run the provided Python script

### Requirements
- Python 3.10+ recommended
- `pandas`

### Steps
1. From the root of the replication package, install dependencies:
   ```bash
   pip install pandas
   ```
2. Run:
   ```bash
   python 4-analysis/scripts/compute_tables.py
   ```
3. The script writes:
   - `4-analysis/outputs/summary_overall.csv`
   - `4-analysis/outputs/summary_by_session.csv`

## Option B: Reproduce in a spreadsheet (no code)
1. Open `2-data/ratings/ratings_tidy.csv` in Excel / Google Sheets.
2. For each dimension column (`accuracy`, `relevance`, `pedagogical_value`, `cognitive_load`, `supportiveness`):
   - compute the **mean** and **count** of scores 0–3
3. To compute per-session summaries, create a pivot table:
   - Rows: `session`
   - Values: mean of each dimension

## Notes
- Each row in `ratings_tidy.csv` represents one rated *prescribed prompt–answer pair*.
- Transcript PDFs may include optional follow-ups; these were allowed but not scored (see `2-data/ratings/data_dictionary.md`).
