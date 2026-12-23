# Step 1: Postgres in Docker

**Status:** built and run by Abhishek on 2026-12-23. Committed to Git and pushed to GitHub.

## What this step will add

A PostgreSQL 17 database that starts with one command and keeps its data when the container is replaced.

## Why

It is the payments app's own database, and the source of all data in the later steps.

## Done when

- [x] `docker-compose.yml` is written
- [x] `docker compose ps` shows `healthy`
- [ ] Data survives `docker compose down` followed by `up`
- [x] The work is committed to Git

## Results and problems solved

- **Volume name mismatch:** the service used `postgres_data`, but the file declared `pgdata`. Compose refuses to start with `refers to undefined volume`. The two names must match.
