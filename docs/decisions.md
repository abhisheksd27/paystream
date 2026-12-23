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

## 3. Let the database maintain updated_at

- **Status:** Built (step 3)
- **Decision:** a trigger sets `updated_at` on every update.
- **Alternatives:** every application sets it in its own code.
- **Why:** later steps copy only changed rows, so one forgotten update would silently lose data.
- **Trade-off:** each update does slightly more work, and a trigger is easy to forget exists.
