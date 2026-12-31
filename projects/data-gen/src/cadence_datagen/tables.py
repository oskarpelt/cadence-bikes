from datetime import date
from typing import ClassVar, Self

from pydantic import AwareDatetime, Field, model_validator

from cadence_datagen.record import Record, pii_field
from cadence_datagen.types import (
    BatchId,
    BikeId,
    Classification,
    Component,
    CustomerId,
    InventoryId,
    InvoiceId,
    InvoiceStatus,
    ModelId,
    Money,
    Plan,
    SubscriptionId,
    SubscriptionStatus,
    TicketId,
    VisitId,
    WorkshopId,
)


class Customer(Record):
    classification: ClassVar[Classification] = Classification.CONFIDENTIAL

    customer_id: CustomerId
    full_name: str = pii_field()
    email: str = pii_field()
    phone: str = pii_field()
    city: str
    signup_date: date
    marketing_consent: bool


class BikeModel(Record):
    classification: ClassVar[Classification] = Classification.PUBLIC

    model_id: ModelId
    name: str
    frame_warranty_months: int = Field(gt=0)
    battery_warranty_months: int = Field(gt=0)


class PartsBatch(Record):
    classification: ClassVar[Classification] = Classification.INTERNAL

    batch_id: BatchId
    component: Component
    supplier: str
    received_date: date


class Bike(Record):
    classification: ClassVar[Classification] = Classification.INTERNAL

    bike_id: BikeId
    model_id: ModelId
    serial_number: str
    brake_batch_id: BatchId
    battery_batch_id: BatchId
    manufactured_date: date


class Subscription(Record):
    classification: ClassVar[Classification] = Classification.CONFIDENTIAL

    subscription_id: SubscriptionId
    customer_id: CustomerId
    bike_id: BikeId
    plan: Plan
    start_date: date
    end_date: date | None
    monthly_fee_eur: Money
    status: SubscriptionStatus

    @model_validator(mode="after")
    def end_date_agrees_with_status(self) -> Self:
        has_ended = self.status is SubscriptionStatus.ENDED
        if has_ended and self.end_date is None:
            raise ValueError(f"{self.subscription_id}: an ended subscription needs an end_date")
        if not has_ended and self.end_date is not None:
            raise ValueError(f"{self.subscription_id}: only an ended subscription has an end_date")
        if self.end_date is not None and self.end_date < self.start_date:
            raise ValueError(f"{self.subscription_id}: end_date is before start_date")
        return self


class Workshop(Record):
    classification: ClassVar[Classification] = Classification.INTERNAL

    workshop_id: WorkshopId
    name: str
    city: str
    weekly_capacity: int = Field(gt=0)
    sla_hours: int = Field(gt=0)


class ServiceVisit(Record):
    classification: ClassVar[Classification] = Classification.INTERNAL

    visit_id: VisitId
    bike_id: BikeId
    workshop_id: WorkshopId
    ticket_id: TicketId | None
    component: Component
    opened_at: AwareDatetime
    completed_at: AwareDatetime | None
    parts_cost_eur: Money
    labor_cost_eur: Money
    covered_by_warranty: bool

    @model_validator(mode="after")
    def completion_is_not_before_opening(self) -> Self:
        if self.completed_at is not None and self.completed_at < self.opened_at:
            raise ValueError(f"{self.visit_id}: completed_at is before opened_at")
        return self

    def repair_hours(self) -> float | None:
        if self.completed_at is None:
            return None
        return (self.completed_at - self.opened_at).total_seconds() / 3600


class InventoryItem(Record):
    classification: ClassVar[Classification] = Classification.INTERNAL

    inventory_id: InventoryId
    component: Component
    workshop_id: WorkshopId
    quantity_on_hand: int = Field(ge=0)
    reorder_level: int = Field(ge=0)


class Invoice(Record):
    classification: ClassVar[Classification] = Classification.CONFIDENTIAL

    invoice_id: InvoiceId
    subscription_id: SubscriptionId
    issued_date: date
    amount_eur: Money
    status: InvoiceStatus
