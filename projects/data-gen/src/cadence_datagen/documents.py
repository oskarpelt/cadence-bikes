from datetime import date
from typing import ClassVar

from pydantic import Field

from cadence_datagen.record import Record
from cadence_datagen.types import Classification, DocumentId, DocumentType


class DocumentMeta(Record):
    classification: ClassVar[Classification] = Classification.INTERNAL

    document_id: DocumentId
    title: str
    document_type: DocumentType
    access_level: Classification
    version: int = Field(ge=1)
    effective_date: date
    source_path: str
