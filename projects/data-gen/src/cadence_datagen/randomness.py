import random
from dataclasses import dataclass
from datetime import date, timedelta

from faker import Faker

FAKER_LOCALE = "fi_FI"


@dataclass(frozen=True)
class Randomness:
    rng: random.Random
    fake: Faker


def make_randomness(seed: int) -> Randomness:
    fake = Faker(FAKER_LOCALE)
    fake.seed_instance(seed)
    return Randomness(rng=random.Random(seed), fake=fake)


def random_date_between(rng: random.Random, start: date, end: date) -> date:
    return start + timedelta(days=rng.randint(0, (end - start).days))
