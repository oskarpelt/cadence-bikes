# Data model

The synthetic data of Cadence Bikes. The pydantic models in `projects/data-gen/src/cadence_datagen/` are the source of truth; this page explains the shape.

## Entities

```text
customers ──< subscriptions >── bikes >── bike_models
    │                             │
    └──< tickets (JSON)           ├── brake_batch_id / battery_batch_id ──> parts_batches
                                  └──< service_visits >── workshops ──< inventory
subscriptions ──< invoices
documents (metadata for the text documents)
```

| Entity | Form | Classification | Notes |
|---|---|---|---|
| customers | table | confidential | name, email, phone are PII |
| bike_models | table | public | warranty lengths per model |
| parts_batches | table | internal | supplier batches of brake and battery parts |
| bikes | table | internal | each bike records the batch of its brakes and battery |
| subscriptions | table | confidential | links a customer to a bike |
| workshops | table | internal | capacity and the repair SLA in hours |
| service_visits | table | internal | opened and completed times give the repair duration |
| inventory | table | internal | parts on hand per workshop |
| invoices | table | confidential | |
| tickets | JSON | confidential | subject, body and resolution are PII |
| documents | metadata | internal | `access_level` is per document |

## Design choices

- **Classification** (public, internal, confidential) is declared on every record type and tested. Later it drives S3 prefixes, Lake Formation tags and which data a user or the model may see.
- **PII is marked per field**, not per table, so the pipeline knows exactly which columns to mask, redact or exclude.
- **Prefixed ids** (`CUS-000001`, `BIK-000001`) make ids self-describing in logs and prevent mixing an id of one entity with another.
- **Every ticket carries `customer_id`**, so access can be enforced in the data layer if a customer-facing persona is added.
- **Batch ids on bikes** exist so the generators can plant a defect pattern (one brake batch with many brake repairs) that a question can discover by joining tables.
- **`sla_hours` per workshop** and visit open/complete times let SQL compute SLA breaches.
- **Money is `Decimal` with two places**, never float. Timestamps are timezone-aware.
- Records are immutable and reject unknown fields, so a generator typo fails loudly.

## Out of scope for this page

The generators, the planted patterns themselves and the document fact sheets arrive in later changes.
