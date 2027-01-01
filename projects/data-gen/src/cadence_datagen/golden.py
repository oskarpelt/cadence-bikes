from enum import StrEnum
from pathlib import Path
from typing import Annotated, ClassVar, Self

from pydantic import StringConstraints, model_validator

from cadence_datagen.record import Record
from cadence_datagen.types import Classification, DocumentId

QuestionId = Annotated[str, StringConstraints(pattern=r"^GD-[0-9]{3}$")]


class QuestionKind(StrEnum):
    DOCUMENT = "document"
    MULTI_DOCUMENT = "multi_document"
    UNANSWERABLE = "unanswerable"


class GoldenQuestion(Record):
    classification: ClassVar[Classification] = Classification.INTERNAL

    question_id: QuestionId
    question: str
    kind: QuestionKind
    expected_answer: str | None
    expected_sources: list[DocumentId]

    @model_validator(mode="after")
    def answer_and_sources_agree_with_kind(self) -> Self:
        if self.kind is QuestionKind.UNANSWERABLE:
            if self.expected_answer is not None or self.expected_sources:
                raise ValueError(f"{self.question_id}: an unanswerable question has no answer")
        elif self.expected_answer is None or not self.expected_sources:
            raise ValueError(f"{self.question_id}: needs an expected answer and a source")
        return self


def read_golden_questions(path: Path) -> list[GoldenQuestion]:
    lines = path.read_text(encoding="utf-8").splitlines()
    return [GoldenQuestion.model_validate_json(line) for line in lines if line.strip()]
