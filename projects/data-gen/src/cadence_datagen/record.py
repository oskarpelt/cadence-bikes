from typing import Any, ClassVar

from pydantic import BaseModel, ConfigDict, Field

from cadence_datagen.types import Classification


class Record(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    classification: ClassVar[Classification]


def pii_field(**options: Any) -> Any:
    return Field(json_schema_extra={"pii": True}, **options)


def pii_field_names(record_type: type[Record]) -> list[str]:
    return [
        name
        for name, field in record_type.model_fields.items()
        if isinstance(field.json_schema_extra, dict) and field.json_schema_extra.get("pii")
    ]
