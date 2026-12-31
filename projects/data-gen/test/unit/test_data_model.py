from datetime import UTC, date, datetime
from decimal import Decimal

import pytest
from pydantic import ValidationError

from cadence_datagen import documents, tables, tickets
from cadence_datagen.record import Record, pii_field_names
from cadence_datagen.tables import Customer, ServiceVisit, Subscription
from cadence_datagen.types import Classification, Component, Plan, SubscriptionStatus

ALL_RECORD_TYPES: list[type[Record]] = Record.__subclasses__()


def make_customer(**overrides: object) -> Customer:
    fields: dict[str, object] = {
        "customer_id": "CUS-000001",
        "full_name": "Test Person",
        "email": "test.person@example.com",
        "phone": "+358401234567",
        "city": "Helsinki",
        "signup_date": date(2025, 1, 15),
        "marketing_consent": True,
    }
    return Customer.model_validate(fields | overrides)


def make_subscription(**overrides: object) -> Subscription:
    fields: dict[str, object] = {
        "subscription_id": "SUB-000001",
        "customer_id": "CUS-000001",
        "bike_id": "BIK-000001",
        "plan": Plan.PLUS,
        "start_date": date(2026, 1, 1),
        "end_date": date(2026, 2, 1),
        "monthly_fee_eur": Decimal("59.00"),
        "status": SubscriptionStatus.ENDED,
    }
    return Subscription.model_validate(fields | overrides)


def make_visit(**overrides: object) -> ServiceVisit:
    fields: dict[str, object] = {
        "visit_id": "VIS-0000001",
        "bike_id": "BIK-000001",
        "workshop_id": "WSH-001",
        "ticket_id": None,
        "component": Component.BRAKES,
        "opened_at": datetime(2026, 3, 2, 8, 0, tzinfo=UTC),
        "completed_at": datetime(2026, 3, 3, 8, 0, tzinfo=UTC),
        "parts_cost_eur": Decimal("12.50"),
        "labor_cost_eur": Decimal("30.00"),
        "covered_by_warranty": True,
    }
    return ServiceVisit.model_validate(fields | overrides)


def test_record_types_are_collected_from_every_module() -> None:
    collected = set(ALL_RECORD_TYPES)
    assert {tables.Customer, tickets.Ticket, documents.DocumentMeta} <= collected


@pytest.mark.parametrize("record_type", ALL_RECORD_TYPES)
def test_every_record_type_declares_a_classification(record_type: type[Record]) -> None:
    assert isinstance(record_type.classification, Classification)


def test_customer_contact_fields_are_marked_as_pii() -> None:
    assert pii_field_names(Customer) == ["full_name", "email", "phone"]


def test_ticket_free_text_fields_are_marked_as_pii() -> None:
    assert pii_field_names(tickets.Ticket) == ["subject", "body", "resolution"]


def test_tables_without_personal_data_have_no_pii_fields() -> None:
    assert pii_field_names(tables.Workshop) == []


def test_customer_id_must_match_its_prefix_format() -> None:
    with pytest.raises(ValidationError):
        make_customer(customer_id="BIK-000001")


def test_unknown_fields_are_rejected() -> None:
    with pytest.raises(ValidationError):
        make_customer(favourite_colour="green")


def test_records_are_immutable() -> None:
    customer = make_customer()
    with pytest.raises(ValidationError):
        customer.city = "Espoo"  # type: ignore[misc]


def test_subscription_cannot_end_before_it_starts() -> None:
    with pytest.raises(ValidationError):
        make_subscription(end_date=date(2025, 12, 1))


def test_ended_subscription_requires_an_end_date() -> None:
    with pytest.raises(ValidationError):
        make_subscription(status=SubscriptionStatus.ENDED, end_date=None)


def test_subscription_that_has_not_ended_cannot_have_an_end_date() -> None:
    with pytest.raises(ValidationError):
        make_subscription(status=SubscriptionStatus.ACTIVE, end_date=date(2026, 6, 1))


def test_ids_reject_non_ascii_digits() -> None:
    with pytest.raises(ValidationError):
        make_customer(customer_id="CUS-\u0660\u0660\u0660\u0660\u0660\u0661")


def test_visit_cannot_complete_before_it_opens() -> None:
    with pytest.raises(ValidationError):
        make_visit(completed_at=datetime(2026, 3, 1, 8, 0, tzinfo=UTC))


def test_repair_hours_is_the_time_between_opening_and_completion() -> None:
    assert make_visit().repair_hours() == 24.0


def test_repair_hours_is_unknown_while_the_visit_is_open() -> None:
    assert make_visit(completed_at=None).repair_hours() is None


def test_money_rejects_more_than_two_decimals() -> None:
    with pytest.raises(ValidationError):
        make_visit(parts_cost_eur=Decimal("12.505"))


def test_timestamps_must_carry_a_timezone() -> None:
    with pytest.raises(ValidationError):
        make_visit(opened_at=datetime(2026, 3, 2, 8, 0))
