import random
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal

from cadence_datagen.randomness import Randomness, random_date_between
from cadence_datagen.settings import GenerationSettings
from cadence_datagen.tables import Bike, BikeModel, Customer, PartsBatch, Subscription
from cadence_datagen.types import Component, Plan, SubscriptionStatus

PLAN_WEIGHTS = {Plan.BASIC: 40, Plan.PLUS: 40, Plan.PREMIUM: 20}
MONTHLY_FEE_EUR = {
    Plan.BASIC: Decimal("39.00"),
    Plan.PLUS: Decimal("59.00"),
    Plan.PREMIUM: Decimal("89.00"),
}
MAX_DAYS_SIGNUP_TO_START = 14
MAX_DAYS_MANUFACTURED_BEFORE_START = 60
MIN_DAYS_MANUFACTURED_BEFORE_START = 5
MIN_DAYS_BEFORE_ENDING = 60
ENDED_RATE = 0.15
PAUSED_RATE = 0.05


@dataclass(frozen=True)
class Fleet:
    bikes: list[Bike]
    subscriptions: list[Subscription]


def generate_fleet(
    settings: GenerationSettings,
    randomness: Randomness,
    customers: list[Customer],
    models: list[BikeModel],
    batches: list[PartsBatch],
) -> Fleet:
    brake_batches = _batches_of(batches, Component.BRAKES)
    battery_batches = _batches_of(batches, Component.BATTERY)
    bikes: list[Bike] = []
    subscriptions: list[Subscription] = []
    for number, customer in enumerate(customers, start=1):
        start_date = _subscription_start(customer, randomness.rng)
        bike = _generate_bike(
            number, start_date, randomness.rng, models, brake_batches, battery_batches
        )
        bikes.append(bike)
        subscriptions.append(
            _generate_subscription(number, customer, bike, start_date, settings, randomness.rng)
        )
    return Fleet(bikes=bikes, subscriptions=subscriptions)


def _batches_of(batches: list[PartsBatch], component: Component) -> list[PartsBatch]:
    return [batch for batch in batches if batch.component is component]


def _subscription_start(customer: Customer, rng: random.Random) -> date:
    return customer.signup_date + timedelta(days=rng.randint(0, MAX_DAYS_SIGNUP_TO_START))


def _generate_bike(
    number: int,
    start_date: date,
    rng: random.Random,
    models: list[BikeModel],
    brake_batches: list[PartsBatch],
    battery_batches: list[PartsBatch],
) -> Bike:
    brake_batch = rng.choice(brake_batches)
    battery_batch = rng.choice(battery_batches)
    manufactured_date = _manufactured_date(start_date, rng, brake_batch, battery_batch)
    return Bike(
        bike_id=f"BIK-{number:06d}",
        model_id=rng.choice(models).model_id,
        serial_number=f"CB-{manufactured_date.year}-{number:06d}",
        brake_batch_id=brake_batch.batch_id,
        battery_batch_id=battery_batch.batch_id,
        manufactured_date=manufactured_date,
    )


def _manufactured_date(
    start_date: date, rng: random.Random, brake_batch: PartsBatch, battery_batch: PartsBatch
) -> date:
    parts_available = max(brake_batch.received_date, battery_batch.received_date) + timedelta(
        days=1
    )
    earliest = max(parts_available, start_date - timedelta(days=MAX_DAYS_MANUFACTURED_BEFORE_START))
    latest = start_date - timedelta(days=MIN_DAYS_MANUFACTURED_BEFORE_START)
    return random_date_between(rng, earliest, latest)


def _generate_subscription(
    number: int,
    customer: Customer,
    bike: Bike,
    start_date: date,
    settings: GenerationSettings,
    rng: random.Random,
) -> Subscription:
    plan = rng.choices(list(PLAN_WEIGHTS), weights=list(PLAN_WEIGHTS.values()))[0]
    status, end_date = _status_and_end_date(start_date, settings.as_of, rng)
    return Subscription(
        subscription_id=f"SUB-{number:06d}",
        customer_id=customer.customer_id,
        bike_id=bike.bike_id,
        plan=plan,
        start_date=start_date,
        end_date=end_date,
        monthly_fee_eur=MONTHLY_FEE_EUR[plan],
        status=status,
    )


def _status_and_end_date(
    start_date: date, as_of: date, rng: random.Random
) -> tuple[SubscriptionStatus, date | None]:
    earliest_end = start_date + timedelta(days=MIN_DAYS_BEFORE_ENDING)
    if earliest_end <= as_of and rng.random() < ENDED_RATE:
        return SubscriptionStatus.ENDED, random_date_between(rng, earliest_end, as_of)
    if rng.random() < PAUSED_RATE:
        return SubscriptionStatus.PAUSED, None
    return SubscriptionStatus.ACTIVE, None
