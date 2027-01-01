from pathlib import Path

import pytest
from pydantic import ValidationError

from cadence_datagen.document_files import read_all_document_meta
from cadence_datagen.golden import GoldenQuestion, QuestionKind, read_golden_questions

SAMPLE_ROOT = Path(__file__).parents[4] / "datasets" / "sample"
DOCUMENTS_ROOT = SAMPLE_ROOT / "documents"
QUESTIONS_FILE = SAMPLE_ROOT / "golden" / "document_questions.jsonl"


def question(**overrides: object) -> GoldenQuestion:
    fields: dict[str, object] = {
        "question_id": "GD-900",
        "question": "Is it covered?",
        "kind": QuestionKind.DOCUMENT,
        "expected_answer": "Yes.",
        "expected_sources": ["DOC-001"],
    }
    return GoldenQuestion.model_validate(fields | overrides)


def test_every_sample_document_has_valid_front_matter() -> None:
    assert len(read_all_document_meta(DOCUMENTS_ROOT)) > 0


def test_document_ids_are_unique() -> None:
    ids = [meta.document_id for meta in read_all_document_meta(DOCUMENTS_ROOT)]
    assert len(set(ids)) == len(ids)


def test_document_source_paths_are_relative_to_the_documents_root() -> None:
    paths = [meta.source_path for meta in read_all_document_meta(DOCUMENTS_ROOT)]
    assert "policies/warranty-policy.md" in paths


def test_golden_question_ids_are_unique() -> None:
    ids = [item.question_id for item in read_golden_questions(QUESTIONS_FILE)]
    assert len(set(ids)) == len(ids)


def test_every_expected_source_is_an_existing_document() -> None:
    document_ids = {meta.document_id for meta in read_all_document_meta(DOCUMENTS_ROOT)}
    cited = {
        source for item in read_golden_questions(QUESTIONS_FILE) for source in item.expected_sources
    }
    assert cited <= document_ids


def test_golden_set_has_every_kind_of_question() -> None:
    kinds = {item.kind for item in read_golden_questions(QUESTIONS_FILE)}
    assert kinds == set(QuestionKind)


def test_unanswerable_question_cannot_have_an_answer() -> None:
    with pytest.raises(ValidationError):
        question(kind=QuestionKind.UNANSWERABLE, expected_sources=[])


def test_answerable_question_needs_a_source() -> None:
    with pytest.raises(ValidationError):
        question(expected_sources=[])
