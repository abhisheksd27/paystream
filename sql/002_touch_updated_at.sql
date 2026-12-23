-- touch_updated_at(): trigger function shared by every table.
-- Runs just before a row is written by an UPDATE and stamps updated_at with the
-- current time, so callers never have to remember to set it themselves.
-- `new` is the version of the row about to be saved; returning it tells
-- Postgres to save that (modified) row.
-- Note: now() is the start time of the transaction, so every row changed in one
-- transaction gets the same timestamp.
create function touch_updated_at() returns trigger  language plpgsql as $$
begin
    new.updated_at = now();
    return new;
end;
$$;

-- customers_touch: before each UPDATE on a customers row, call touch_updated_at()
-- so customers.updated_at always reflects the last change.
create trigger customers_touch before update on customers for each row execute procedure touch_updated_at();

-- merchants_touch: same for merchants.updated_at.
create trigger merchants_touch before update on merchants for each row execute procedure touch_updated_at();

-- payments_touch: same for payments.updated_at. This matters most here: a status
-- change (INITIATED -> SUCCESS, etc.) bumps updated_at, which is what
-- payment_updated_at_idx and any "changed since" incremental reads rely on.
create trigger payments_touch before update on payments for each row execute procedure touch_updated_at();
