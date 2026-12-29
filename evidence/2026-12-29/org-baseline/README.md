# Coastline Retail Group org baseline (29 December 2026)

Date: 29/12/2026 (Australia/Sydney). Org alias: `coastline` (Developer Edition). Read-only baseline check — no org records or Data Cloud streams modified.

## Company Information snapshot (29/12/2026)
- Developer Edition (`CAN98`), `en_AU`, `Australia/Sydney` (AEDT), `AUD` (multi-currency off), Fiscal Year July.
- Data space: **88 KB (2%)** · File space: **17 KB (0%)** · API requests (24h): **6 / 15,000**.
- Active licences: Salesforce **2 / 4 used (2 remaining)** · Analytics Cloud Integration User **2 / 2** · Chatter Free **1 / 5,000** · External Apps Login **0 / 40** · Salesforce Integration **0 / 1**.

## CLI check (`salesforce-dev`, `main...origin/main`)
- `Organization`: `Coastline Retail Group`, `DefaultLocaleSidKey = en_AU`, `TimeZoneSidKey = Australia/Sydney`.
- Note on counts: `sf data query -r csv` printed only the `count(Id)` header row for `Account`, `Contact`, and `Order`. `Account` was previously confirmed `0` on 20/12/2026; re-verify `Contact` and `Order` using `SELECT COUNT() FROM <Object>` (without `-r csv`) if exact counts are needed before ingestion.

## Week 1 deliverable prepared
- Design: [`deliverables/week-1-source-design.md`](../../../deliverables/week-1-source-design.md)
- Seed generator: [`scripts/week-1/generate_seed_data.py`](../../../scripts/week-1/generate_seed_data.py)
- Synthetic CSVs (`seed/week-1/`): POS customers/orders, e-commerce customers/orders, and loyalty app members (deliberate duplicates across the three sources; `.example` emails and reserved AU test phone numbers only).
- **Not yet uploaded/ingested into Data Cloud.**

## Privacy
- No Org IDs, Setup URLs, usernames, tokens, real customer data or raw screenshots included.
