# Data dictionary

This replication package contains (i) materials used in the intervention (prompts, tutor system prompt, knowledge checks),
(ii) a redacted sample of interaction transcripts (PDF exports), and (iii) instructor ratings for a scored sample of prompt–answer pairs.

## Files

### `2-data/ratings/ratings_tidy.csv`
Tidy (long-format) rubric ratings for the scored sample.

**Row unit:** one *prompt–answer pair* rated on the five rubric dimensions.

**Columns**
- `session` (string): one of `session1`, `session2`, `session3`.
- `prompt_id` (string): identifier of the prescribed prompt (`prompt_1.1`, …, `prompt_3.2`). See `1-materials/prescribed-prompts.md`.
- `student_id` (string): pseudonymized student identifier (`student_01`, …).
- `rater` (string): rater identifier. In this file: `instructor`.
- `accuracy` (int): rubric score (0–3).
- `relevance` (int): rubric score (0–3).
- `pedagogical_value` (int): rubric score (0–3).
- `cognitive_load` (int): rubric score (0–3). Higher = lower load / better clarity & conciseness (as defined in the paper rubric).
- `supportiveness` (int): rubric score (0–3).

**Scale:** 0 = Unsatisfactory, 1 = Developing, 2 = Proficient, 3 = Exemplary (see paper / rubric definition).

### `2-data/transcripts_index.csv`
Index of included transcript exports.

**Row unit:** one transcript PDF (per student per session).

**Columns**
- `session` (string): `session1` / `session2` / `session3`.
- `student_id` (string): pseudonymized student identifier.
- `file` (string): relative path to the transcript PDF.

### Transcript PDFs: `2-data/transcripts/session*/student*.pdf`
Redacted transcript exports produced by students (sample).

**Content notes**
- Each PDF may include the two prescribed prompts for that session and any optional follow-up questions the student asked.
- The paper’s *scored dataset* includes only the prescribed prompt–answer pairs (see `ratings_tidy.csv`). Optional follow-ups, if present in PDFs, were allowed but not scored.

## Dimension definitions
Definitions are provided in the paper and correspond to the rubric used for scoring:
- Accuracy of information
- Relevance
- Pedagogical value (depth & learning contribution)
- Cognitive load (clarity, conciseness & accessibility)
- Support and encouragement (supportiveness)
