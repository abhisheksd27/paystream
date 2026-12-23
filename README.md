# PayStream

A data platform for a made-up UPI payments app, built one step at a time to learn data engineering.

## Goal

- No payment is lost or counted twice.
- Fraud alerts arrive within seconds, and business reports by the next morning.
- Any table can be rebuilt from raw data.

## Progress

| Step | What it adds | Status |
| --- | --- | --- |
| [1. Postgres in Docker](docs/step-01-postgres-docker.md) | The app's database | Built and committed |
| [2. Payments tables](docs/step-02-payments-tables.md) | Customers, merchants and payments | Built and committed |
| [3. Payment generator](docs/step-03-payment-generator.md) | Realistic payments that change over time | Built and committed |

Only steps that have been started are listed.

## How to run it

Run these from the `paystream` folder. The two SQL commands are only for a new, empty database.

```bash
# Start Postgres and wait until it is healthy
docker compose up -d --wait

# Create the tables
docker compose exec -T postgres psql -U paystream -v ON_ERROR_STOP=1 --single-transaction < sql/001_schema.sql

# Create the updated_at trigger
docker compose exec -T postgres psql -U paystream -v ON_ERROR_STOP=1 --single-transaction < sql/002_touch_updated_at.sql

# Switch to the Python environment (see the step 3 page to create it)
source .venv/bin/activate

# Create 10,000 payments
python app/generate_payments.py
```

## Documentation

- `docs/step-NN-*.md`: one page per step, with what was built, how to run it, and problems solved.
- [docs/decisions.md](docs/decisions.md): why each design choice was made.
