from datetime import timedelta

from cadence_datagen.randomness import Randomness, random_date_between
from cadence_datagen.settings import GenerationSettings
from cadence_datagen.tables import Customer

CITY_WEIGHTS = {
    "Helsinki": 45,
    "Espoo": 20,
    "Vantaa": 12,
    "Tampere": 13,
    "Turku": 10,
}
SIGNUP_WINDOW_DAYS = 3 * 365
MINIMUM_TENURE_DAYS = 30
MARKETING_CONSENT_RATE = 0.6


def generate_customers(settings: GenerationSettings, randomness: Randomness) -> list[Customer]:
    return [
        _generate_customer(number, settings, randomness)
        for number in range(1, settings.customer_count + 1)
    ]


def _generate_customer(
    number: int, settings: GenerationSettings, randomness: Randomness
) -> Customer:
    rng, fake = randomness.rng, randomness.fake
    latest_signup = settings.as_of - timedelta(days=MINIMUM_TENURE_DAYS)
    earliest_signup = settings.as_of - timedelta(days=SIGNUP_WINDOW_DAYS)
    return Customer(
        customer_id=f"CUS-{number:06d}",
        full_name=fake.name(),
        email=fake.safe_email(),
        phone=fake.phone_number(),
        city=rng.choices(list(CITY_WEIGHTS), weights=list(CITY_WEIGHTS.values()))[0],
        signup_date=random_date_between(rng, earliest_signup, latest_signup),
        marketing_consent=rng.random() < MARKETING_CONSENT_RATE,
    )
