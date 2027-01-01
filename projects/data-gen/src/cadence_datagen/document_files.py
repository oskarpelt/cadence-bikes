from pathlib import Path

from cadence_datagen.documents import DocumentMeta

FRONT_MATTER_DELIMITER = "---"


def read_document_meta(path: Path, *, root: Path) -> DocumentMeta:
    fields = _parse_front_matter(path.read_text(encoding="utf-8"))
    return DocumentMeta.model_validate(fields | {"source_path": path.relative_to(root).as_posix()})


def read_all_document_meta(root: Path) -> list[DocumentMeta]:
    return [read_document_meta(path, root=root) for path in sorted(root.rglob("*.md"))]


def _parse_front_matter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0] != FRONT_MATTER_DELIMITER:
        raise ValueError("document does not start with front matter")
    end = lines.index(FRONT_MATTER_DELIMITER, 1)
    return dict(_split_field(line) for line in lines[1:end])


def _split_field(line: str) -> tuple[str, str]:
    key, _, value = line.partition(":")
    return key.strip(), value.strip()
