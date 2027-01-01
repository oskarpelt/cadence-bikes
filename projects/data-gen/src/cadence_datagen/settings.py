from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class GenerationSettings:
    seed: int = 42
    customer_count: int = 500
    as_of: date = date(2026, 12, 31)
