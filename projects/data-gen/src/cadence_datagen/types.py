from decimal import Decimal
from enum import StrEnum
from typing import Annotated

from pydantic import Field, StringConstraints

CustomerId = Annotated[str, StringConstraints(pattern=r"^CUS-[0-9]{6}$")]
ModelId = Annotated[str, StringConstraints(pattern=r"^MOD-[0-9]{3}$")]
BikeId = Annotated[str, StringConstraints(pattern=r"^BIK-[0-9]{6}$")]
BatchId = Annotated[str, StringConstraints(pattern=r"^BAT-[0-9]{4}$")]
SubscriptionId = Annotated[str, StringConstraints(pattern=r"^SUB-[0-9]{6}$")]
WorkshopId = Annotated[str, StringConstraints(pattern=r"^WSH-[0-9]{3}$")]
VisitId = Annotated[str, StringConstraints(pattern=r"^VIS-[0-9]{7}$")]
TicketId = Annotated[str, StringConstraints(pattern=r"^TCK-[0-9]{6}$")]
InvoiceId = Annotated[str, StringConstraints(pattern=r"^INV-[0-9]{7}$")]
InventoryId = Annotated[str, StringConstraints(pattern=r"^INVT-[0-9]{5}$")]
DocumentId = Annotated[str, StringConstraints(pattern=r"^DOC-[0-9]{3}$")]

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
