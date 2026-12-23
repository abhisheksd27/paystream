# Design decisions

One entry per decision, newest last. **Planned** means chosen but not built yet.

## 1. Keep database files in a Docker volume

- **Status:** Built (step 1)
- **Decision:** the Postgres container is disposable, and its data lives in a named volume.
- **Alternatives:** install Postgres directly on the Mac, or use a managed cloud database.
- **Why:** it is free, and anyone can repeat the setup with one command.
- **Trade-off:** the data sits on one disk, with no replicas or automatic backups. That is fine for learning, but not for production.

## 2. Normalise the app's tables

- **Status:** Built (step 2)
- **Decision:** store each fact once, in `customers`, `merchants` and `payments`, and join when reading.
- **Alternatives:** one wide table that repeats customer and merchant details on every payment.
- **Why:** writes stay small, and a merchant rename changes one row.
- **Trade-off:** reports need joins. A star schema for analysts comes in a later step.
