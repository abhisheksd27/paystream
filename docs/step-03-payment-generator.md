# Step 3: Trigger and payment generator

**Status:** built and run by Abhishek on 2026-12-23. Committed to Git and pushed to GitHub.

## What this step adds

- `sql/002_touch_updated_at.sql`: a trigger that sets `updated_at` on every update of the three tables.
- `app/generate_payments.py`: creates customers, merchants and payments, then settles or refunds some of them.
- `requirements.txt` and `.gitignore`: the Python packages the project needs, and the files Git should skip.

The generator gives a few merchants most of the payments on purpose. This skew is needed for the Spark step.

## How to run it

From the `paystream` folder:

```bash
# Create the trigger, only once per database
docker compose exec -T postgres psql -U paystream -v ON_ERROR_STOP=1 --single-transaction < sql/002_touch_updated_at.sql

# Create a private Python environment, only once
python3 -m venv .venv

# Switch this terminal to that environment
source .venv/bin/activate

# Install the packages
pip install -r requirements.txt

# Create 10,000 payments
python app/generate_payments.py
```

## Done when

- [x] The trigger file is written
- [x] The generator is written and runs
- [ ] Stopping a run halfway leaves the row count unchanged
- [x] The work is committed to Git
