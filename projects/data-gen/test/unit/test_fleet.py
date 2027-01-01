from datetime import timedelta

from cadence_datagen.customers import generate_customers
from cadence_datagen.fleet import Fleet, generate_fleet
from cadence_datagen.randomness import make_randomness
from cadence_datagen.reference import bike_models, parts_batches
from cadence_datagen.settings import GenerationSettings
from cadence_datagen.types import SubscriptionStatus

SETTINGS = GenerationSettings(seed=11, customer_count=300)


def build_fleet(settings: GenerationSettings = SETTINGS) -> Fleet:
    randomness = make_randomness(settings.seed)
    customers = generate_customers(settings, randomness)
    return generate_fleet(settings, randomness, customers, bike_models(), parts_batches())


def test_every_customer_gets_one_bike_and_one_subscription() -> None:
    fleet = build_fleet()
    assert (len(fleet.bikes), len(fleet.subscriptions)) == (300, 300)


def test_same_seed_gives_an_identical_fleet() -> None:
    assert build_fleet() == build_fleet()


def test_bikes_reference_existing_models_and_batches() -> None:
    fleet = build_fleet()
    model_ids = {model.model_id for model in bike_models()}
    batch_ids = {batch.batch_id for batch in parts_batches()}
    assert all(
        bike.model_id in model_ids
        and bike.brake_batch_id in batch_ids
        and bike.battery_batch_id in batch_ids
        for bike in fleet.bikes
    )


def test_bikes_are_made_after_their_parts_arrived() -> None:
    fleet = build_fleet()
    received = {batch.batch_id: batch.received_date for batch in parts_batches()}
    assert all(
        bike.manufactured_date > received[bike.brake_batch_id]
        and bike.manufactured_date > received[bike.battery_batch_id]
        for bike in fleet.bikes
    )


def test_bikes_are_made_before_their_subscription_starts() -> None:
    fleet = build_fleet()
    start_by_bike = {sub.bike_id: sub.start_date for sub in fleet.subscriptions}
    assert all(bike.manufactured_date < start_by_bike[bike.bike_id] for bike in fleet.bikes)


def test_no_subscription_starts_after_the_as_of_date() -> None:
    fleet = build_fleet()
    assert all(sub.start_date <= SETTINGS.as_of for sub in fleet.subscriptions)


def test_ended_subscriptions_end_between_start_plus_minimum_and_as_of() -> None:
    fleet = build_fleet()
    ended = [sub for sub in fleet.subscriptions if sub.status is SubscriptionStatus.ENDED]
    assert ended
    assert all(
        sub.end_date is not None
        and sub.start_date + timedelta(days=60) <= sub.end_date <= SETTINGS.as_of
        for sub in ended
    )


def test_all_three_statuses_occur() -> None:
    fleet = build_fleet()
    assert {sub.status for sub in fleet.subscriptions} == set(SubscriptionStatus)


def test_serial_numbers_are_unique() -> None:
    serials = [bike.serial_number for bike in build_fleet().bikes]
    assert len(set(serials)) == len(serials)
