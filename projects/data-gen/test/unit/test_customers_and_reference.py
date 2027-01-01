from datetime import timedelta

from cadence_datagen.customers import MINIMUM_TENURE_DAYS, generate_customers
from cadence_datagen.randomness import make_randomness
from cadence_datagen.reference import bike_models, parts_batches, workshops
from cadence_datagen.settings import GenerationSettings
from cadence_datagen.tables import Customer
from cadence_datagen.types import Component

SETTINGS = GenerationSettings(seed=7, customer_count=50)


def generate(settings: GenerationSettings = SETTINGS) -> list[Customer]:
    return generate_customers(settings, make_randomness(settings.seed))


def test_generates_the_requested_number_of_customers() -> None:
    assert len(generate()) == 50


def test_same_seed_gives_identical_customers() -> None:
    assert generate() == generate()


def test_different_seed_gives_different_customers() -> None:
    other = GenerationSettings(seed=8, customer_count=50)
    assert generate() != generate(other)


def test_customer_ids_are_unique() -> None:
    ids = [customer.customer_id for customer in generate()]
    assert len(set(ids)) == len(ids)


def test_emails_use_reserved_example_domains() -> None:
    assert all(
        customer.email.endswith(("example.com", "example.org", "example.net"))
        for customer in generate()
    )


def test_customers_signed_up_before_the_minimum_tenure_cutoff() -> None:
    cutoff = SETTINGS.as_of - timedelta(days=MINIMUM_TENURE_DAYS)
    assert all(customer.signup_date <= cutoff for customer in generate())


def test_workshop_ids_are_unique() -> None:
    ids = [workshop.workshop_id for workshop in workshops()]
    assert len(set(ids)) == len(ids)


def test_one_workshop_has_a_longer_sla() -> None:
    assert sorted({workshop.sla_hours for workshop in workshops()}) == [48, 72]


def test_parts_batches_cover_brakes_and_batteries() -> None:
    assert {batch.component for batch in parts_batches()} == {Component.BRAKES, Component.BATTERY}


def test_parts_batch_ids_are_unique() -> None:
    ids = [batch.batch_id for batch in parts_batches()]
    assert len(set(ids)) == len(ids)


def test_bike_model_ids_are_unique() -> None:
    ids = [model.model_id for model in bike_models()]
    assert len(set(ids)) == len(ids)
