from decimal import Decimal
from enum import StrEnum
from typing import Annotated

from pydantic import Field, StringConstraints

CustomerId = Annotated[str, StringConstraints(pattern=r"^CUS-\d{6}$")]
ModelId = Annotated[str, StringConstraints(pattern=r"^MOD-\d{3}$")]
BikeId = Annotated[str, StringConstraints(pattern=r"^BIK-\d{6}$")]
BatchId = Annotated[str, StringConstraints(pattern=r"^BAT-\d{4}$")]
SubscriptionId = Annotated[str, StringConstraints(pattern=r"^SUB-\d{6}$")]
WorkshopId = Annotated[str, StringConstraints(pattern=r"^WSH-\d{3}$")]
VisitId = Annotated[str, StringConstraints(pattern=r"^VIS-\d{7}$")]
TicketId = Annotated[str, StringConstraints(pattern=r"^TCK-\d{6}$")]
InvoiceId = Annotated[str, StringConstraints(pattern=r"^INV-\d{7}$")]
InventoryId = Annotated[str, StringConstraints(pattern=r"^INVT-\d{5}$")]
DocumentId = Annotated[str, StringConstraints(pattern=r"^DOC-\d{3}$")]

Money = Annotated[Decimal, Field(ge=0, decimal_places=2)]


class Classification(StrEnum):
    PUBLIC = "public"
    INTERNAL = "internal"
    CONFIDENTIAL = "confidential"


class Component(StrEnum):
    BRAKES = "brakes"
    BATTERY = "battery"
    FRAME = "frame"
    MOTOR = "motor"
    TIRES = "tires"
    ELECTRONICS = "electronics"


class Plan(StrEnum):
    BASIC = "basic"
    PLUS = "plus"
    PREMIUM = "premium"


class SubscriptionStatus(StrEnum):
    ACTIVE = "active"
    PAUSED = "paused"
    ENDED = "ended"


class InvoiceStatus(StrEnum):
    PAID = "paid"
    OPEN = "open"
    OVERDUE = "overdue"


class TicketChannel(StrEnum):
    EMAIL = "email"
    CHAT = "chat"
    PHONE_NOTE = "phone_note"
    WEB_FORM = "web_form"


class TicketTopic(StrEnum):
    REPAIR = "repair"
    BILLING = "billing"
    WARRANTY = "warranty"
    GENERAL = "general"


class TicketPriority(StrEnum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"


class TicketStatus(StrEnum):
    OPEN = "open"
    PENDING = "pending"
    RESOLVED = "resolved"


class DocumentType(StrEnum):
    MANUAL = "manual"
    POLICY = "policy"
    RUNBOOK = "runbook"
    FAQ = "faq"
    WIKI = "wiki"
