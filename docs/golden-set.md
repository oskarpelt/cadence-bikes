# Golden question set

Questions with known answers, used to score the assistant. The document questions live in `datasets/sample/golden/document_questions.jsonl`, and the schema is `GoldenQuestion` in `projects/data-gen/src/cadence_datagen/golden.py`.

## Fields

| Field | Meaning |
|---|---|
| `question_id` | `GD-nnn`, unique |
| `question` | What a staff member would ask |
| `kind` | `document` (one document), `multi_document` (needs facts from several), `unanswerable` (the documents do not say) |
| `expected_answer` | The key facts a correct answer contains; `null` for unanswerable |
| `expected_sources` | Documents that support the answer |

## Scoring rules

- **Retrieval** passes when at least one of the `expected_sources` is among the retrieved documents. Several sources are listed when more than one document states the fact.
- **Answer** is judged against `expected_answer` for the key facts, not the exact wording.
- **Unanswerable** questions pass only when the assistant says the documents do not contain the answer and cites nothing.

## Keeping it correct

- Every answer is derived from the sample documents in `datasets/sample/documents/`, never from a model.
- Tests check that each `expected_sources` id is an existing document, that ids are unique, and that unanswerable questions carry no answer or source.
- When a document changes, update the affected questions in the same pull request.
