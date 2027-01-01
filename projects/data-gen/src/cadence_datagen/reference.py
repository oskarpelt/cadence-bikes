from datetime import date

from cadence_datagen.tables import BikeModel, PartsBatch, Workshop
from cadence_datagen.types import Component


def bike_models() -> list[BikeModel]:
    return [
        BikeModel(
            model_id="MOD-001",
            name="Cadence City",
            frame_warranty_months=24,
            battery_warranty_months=12,
        ),
        BikeModel(
            model_id="MOD-002",
            name="Cadence Trail",
            frame_warranty_months=24,
            battery_warranty_months=12,
        ),
        BikeModel(
            model_id="MOD-003",
            name="Cadence Cargo",
            frame_warranty_months=36,
            battery_warranty_months=24,
        ),
    ]


def workshops() -> list[Workshop]:
    sites = [
        ("Helsinki Central", "Helsinki", 120, 48),
        ("Helsinki East", "Helsinki", 90, 48),
        ("Espoo", "Espoo", 80, 48),
        ("Vantaa", "Vantaa", 70, 48),
        ("Tampere", "Tampere", 60, 48),
        ("Turku", "Turku", 50, 72),
    ]
    return [
        Workshop(
            workshop_id=f"WSH-{number:03d}",
            name=f"Cadence Service {name}",
            city=city,
            weekly_capacity=capacity,
            sla_hours=sla_hours,
        )
        for number, (name, city, capacity, sla_hours) in enumerate(sites, start=1)
    ]


def parts_batches() -> list[PartsBatch]:
    brake_batches = [
        PartsBatch(
            batch_id=f"BAT-{number:04d}",
            component=Component.BRAKES,
            supplier="Nordbrake Components",
            received_date=date(2023, number + 4, 10),
        )
        for number in range(1, 9)
    ]
    battery_batches = [
        PartsBatch(
            batch_id=f"BAT-{number:04d}",
            component=Component.BATTERY,
            supplier="Voltcell Energy",
            received_date=date(2023, number - 95, 20),
        )
        for number in range(101, 105)
    ]
    return brake_batches + battery_batches
