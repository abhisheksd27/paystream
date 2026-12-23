import argparse  # reads options typed after the command, like --payments 500
import os        # reads settings from the computer's environment
import random    # makes random choices and amounts

import psycopg   # lets Python talk to Postgres

# Database address: use PAYSTREAM_DB if it is set, otherwise the local database
DB_URL = os.environ.get(
    "PAYSTREAM_DB", "postgresql://paystream:paystream@localhost:5432/paystream"
)

# Values we pick from when creating fake data
CITIES = ["Bengaluru", "Mumbai", "Delhi", "Hyderabad", "Chennai", "Pune", "Kolkata"]
CATEGORIES = ["grocery", "food", "travel", "fuel", "recharge", "shopping"]
CUSTOMERS = 5_000  # how many customers to create
MERCHANTS = 300    # how many merchants to create


# Create customers and merchants, only the first time
def seed_people(conn):
    # Count the customers already in the table
    existing = conn.execute("SELECT count(*) FROM customers").fetchone()[0]
    # Stop here if they already exist, so running again is safe
    if existing >= CUSTOMERS:
        return
    with conn.cursor() as cur:
        # COPY streams many rows at once, faster than one INSERT per row
        with cur.copy("COPY customers (upi_handle, city) FROM STDIN") as copy:
            for i in range(CUSTOMERS):
                copy.write_row((f"user{i}@paystream", random.choice(CITIES)))
        with cur.copy("COPY merchants (name, category) FROM STDIN") as copy:
            for i in range(MERCHANTS):
                copy.write_row((f"Merchant {i}", random.choice(CATEGORIES)))


# Create new payments, all starting as INITIATED
def create_payments(conn, count):
    # Get every real customer and merchant ID
    customers = [row[0] for row in conn.execute("SELECT customer_id FROM customers")]
    merchants = [row[0] for row in conn.execute("SELECT merchant_id FROM merchants")]
    # First merchant gets weight 1, next 1/2, then 1/3: a few get most payments (skew)
    weights = [1 / (rank + 1) for rank in range(len(merchants))]
    # Pick one merchant per payment, using those weights
    chosen = random.choices(merchants, weights=weights, k=count)
    with conn.cursor() as cur:
        with cur.copy(
            "COPY payments (customer_id, merchant_id, amount_paise) FROM STDIN"
        ) as copy:
            for merchant_id in chosen:
                # Mostly small amounts, a few large ones, never below 100 paise (1 rupee)
                amount = max(100, int(random.lognormvariate(10.5, 1.2)))
                copy.write_row((random.choice(customers), merchant_id, amount))


# Change the status of payments, as a real app does later
def settle_payments(conn):
    # Refund about 2% of payments that succeeded earlier
    conn.execute(
        """UPDATE payments SET status = 'REFUNDED'
           WHERE status = 'SUCCESS' AND random() < 0.02"""
    )
    # Settle about 95% of open payments: 93% succeed, the rest fail
    conn.execute(
        """UPDATE payments
           SET status = CASE WHEN random() < 0.93 THEN 'SUCCESS' ELSE 'FAILED' END
           WHERE status = 'INITIATED' AND random() < 0.95"""
    )


# The main steps, in order
def main():
    # Read --payments from the command, 10,000 if it is not given
    parser = argparse.ArgumentParser()
    parser.add_argument("--payments", type=int, default=10_000)
    args = parser.parse_args()

    # Transaction 1: create data. Saved at the end, or undone if there is an error
    with psycopg.connect(DB_URL) as conn:
        seed_people(conn)
        create_payments(conn, args.payments)

    # Transaction 2: settle later, so updated_at differs from created_at
    with psycopg.connect(DB_URL) as conn:
        settle_payments(conn)
        total = conn.execute("SELECT count(*) FROM payments").fetchone()[0]

    print(f"created {args.payments:,} payments, the table now has {total:,}")


# Run main() only when this file is started directly
if __name__ == "__main__":
    main()