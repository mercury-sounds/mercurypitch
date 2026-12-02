# migrations-perks — prod-release automated, never mutated by dev CI

This chain belongs to the shared `mercurypitch-perks` database. **Dev deploys
never apply it automatically** because dev and prod share this single database,
so mutating it on a `main` push would touch prod. **Production releases**
(`deploy-db.yml` with `DEPLOY_ENV == 'prod'`) capture a D1 Time Travel restore
bookmark for `mercurypitch-perks` and apply pending migrations via:

```
wrangler d1 migrations apply mercurypitch-perks --remote --env prod
```

If you need a new `migrations-perks` column on dev *before* cutting a release
tag, apply it deliberately by hand first using the command below.

## Applying a new migration

```bash
cd workers/db-worker
pnpm exec wrangler d1 migrations apply mercurypitch-perks --remote
```

One command, no `--env`: dev and prod share this database, so it has one
schema and is migrated once. `wrangler` records applied files in
`d1_migrations`, so re-running is safe.

Verify afterwards:

```bash
pnpm exec wrangler d1 execute mercurypitch-perks --remote \
  --command "SELECT name FROM sqlite_master WHERE type='table'"
```

## Why it is not wired into CI

Applying this chain from a pipeline means a **dev** deploy writes schema to
a database **prod** reads — the two share one D1 by design, so there is no
dev-only copy to practice on. That crosses the project's "never touch
prod" line, so it stays a deliberate manual step rather than something a
merge does on your behalf. Automate it only alongside a decision about
which pipeline owns this database.

## Current state

`0001_perkGrants.sql` is applied. Confirm before assuming:

```bash
pnpm exec wrangler d1 execute mercurypitch-perks --remote \
  --command "SELECT * FROM d1_migrations"
```
