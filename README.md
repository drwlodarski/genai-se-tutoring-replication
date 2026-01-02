# Replication package: From Knowledge Gaps to Classroom Readiness

This repository contains the replication package for the paper **“From Knowledge Gaps to Classroom Readiness: a playbook for Generative AI-enabled Software Engineering tutoring”**.

It provides:
- **Prescribed prompts** used in the upskilling workflow
- The **tutor system prompt** (configuration)
- **Knowledge-check / reflection prompts**
- A **sample** of student transcript exports (PDFs) and **instructor rubric ratings** for the scored prompt–answer pairs
- Minimal scripts to reproduce summary tables from the ratings file

## Package contents (quick map)

### Materials (`1-materials/`)
- `prescribed-prompts.md` — full text of the six prescribed prompts (IDs 1.1–3.2)
- `system-prompt.md` — tutor system prompt used to configure the assistant
- `knowledge-checks.md` — knowledge-check / reflection questions per session

### Data (`2-data/`)
- `ratings/ratings_tidy.csv` — tidy rubric ratings for the scored sample (one row per prompt–answer pair)
- `ratings/data_dictionary.md` — definitions of all columns and notes on transcript scope
- `transcripts/` — sample transcript exports (PDFs), organized by session
- `transcripts_index.csv` — index of included PDFs

### Reproducing reported summaries (`3-analysis/`)
- `scripts/compute_tables.py` — generates summary tables (means and distributions) from `ratings_tidy.csv`
- `outputs/` — output CSV files written by the script

## How to reproduce basic results
See `reproduce-results.md`.

## Data use and ethics
See `ANONYMIZATION-ETHICS.md`.