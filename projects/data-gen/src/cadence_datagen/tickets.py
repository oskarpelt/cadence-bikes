from typing import ClassVar

from pydantic import AwareDatetime

from cadence_datagen.record import Record, pii_field
from cadence_datagen.types import (
    BikeId,
    Classification,
    Component,
    CustomerId,
    TicketChannel,
    TicketId,
    TicketPriority,
    TicketStatus,
    TicketTopic,
)


class Ticket(Record):
    classification: ClassVar[Classification] = Classification.CONFIDENTIAL

    ticket_id: TicketId
    customer_id: CustomerId
    bike_id: BikeId | None
    created_at: AwareDatetime
    channel: TicketChannel
    topic: TicketTopic
    component: Component | None
    priority: TicketPriority
    status: TicketStatus
    subject: str = pii_field()
    body: str = pii_field()
    resolution: str | None = pii_field()
