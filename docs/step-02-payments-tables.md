# Step 2: Customers, merchants and payments tables

**Status:** built and run by Abhishek on 2026-12-23. Committed to Git and pushed to GitHub.

## What this step adds

Three normalised tables that reject bad data. In `payments`, one row is one payment, showing its latest status.

| Table | One row is | Main rules |
| --- | --- | --- |
| `customers` | One customer | `upi_handle` is unique |
| `merchants` | One merchant | All details are required |
| `payments` | One payment | Customer and merchant must exist, amount is above zero, status is one of four values |

Money is stored in paise as a whole number, so ₹45.00 is `4500`.

## How to run it

From the `paystream` folder:

```bash
# Create the three tables, or nothing if there is an error
docker compose exec -T postgres psql -U paystream -v ON_ERROR_STOP=1 --single-transaction < sql/001_schema.sql
```

## Done when

- [x] `sql/001_schema.sql` is written
- [x] `\dt` lists the three tables
- [x] The first payment is in, and bad data is rejected
- [x] The work is committed to Git

## Results and problems solved

- **Wrong column name:** `merchants` was first typed with `city` instead of `category`. Changing the file does not change a table that already exists, so a live table also needs `ALTER TABLE merchants RENAME COLUMN city TO category;`.
