import assert from 'node:assert/strict'
import { readdirSync, readFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import test from 'node:test'
import { fileURLToPath } from 'node:url'

const REPO_ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const MAIN_MIGRATIONS_DIR = resolve(REPO_ROOT, 'workers/db-worker/migrations')
const PERKS_MIGRATIONS_DIR = resolve(
  REPO_ROOT,
  'workers/db-worker/migrations-perks',
)
const DEPLOY_DB_WORKFLOW = resolve(REPO_ROOT, '.github/workflows/deploy-db.yml')

// Historical duplicate prefixes that shipped before this guard existed.
// Never add new entries here — always pick the next unused 4-digit prefix.
const LEGACY_DUPLICATE_PREFIXES = new Map([
  ['0016', 2],
  ['0025', 2],
])

function findDuplicateMigrationPrefixes(dir, allowlist = new Map()) {
  const files = readdirSync(dir)
    .filter((name) => name.endsWith('.sql'))
    .sort()
  const byPrefix = new Map()
  for (const name of files) {
    const match = /^(\d{4})_/.exec(name)
    assert.ok(
      match,
      `Migration ${name} in ${dir} must start with a 4-digit numeric prefix (NNNN_)`,
    )
    const prefix = match[1]
    const list = byPrefix.get(prefix) ?? []
    list.push(name)
    byPrefix.set(prefix, list)
  }
  const violations = []
  for (const [prefix, list] of byPrefix) {
    const maxAllowed = allowlist.get(prefix) ?? 1
    if (list.length > maxAllowed) {
      violations.push(`${prefix}: ${list.join(', ')}`)
    }
  }
  return violations
}

test('workers/db-worker/migrations has no new duplicate numeric prefixes', () => {
  const violations = findDuplicateMigrationPrefixes(
    MAIN_MIGRATIONS_DIR,
    LEGACY_DUPLICATE_PREFIXES,
  )
  assert.deepEqual(violations, [])
})

test('workers/db-worker/migrations-perks has unique numeric prefixes', () => {
  const violations = findDuplicateMigrationPrefixes(PERKS_MIGRATIONS_DIR)
  assert.deepEqual(violations, [])
})

test('deploy-db.yml backs up prod non-destructively (stage-and-verify before pruning old backup)', () => {
  const workflow = readFileSync(DEPLOY_DB_WORKFLOW, 'utf8')
  const backupBlockStart = workflow.indexOf('name: Back up prod database')
  assert.notEqual(backupBlockStart, -1, 'Expected prod backup step')
  const nextStepStart = workflow.indexOf(
    'name: Reconcile schema',
    backupBlockStart,
  )
  assert.notEqual(
    nextStepStart,
    -1,
    'Expected Reconcile schema step after backup',
  )
  const backupBlock = workflow.slice(backupBlockStart, nextStepStart)

  // Captures Time Travel restore points for BOTH main DB and shared PERKS_DB.
  assert.match(
    backupBlock,
    /wrangler d1 time-travel info "\$\{DB_NAME\}"/,
    'Backup step must capture Time Travel bookmark for main DB',
  )
  assert.match(
    backupBlock,
    /wrangler d1 time-travel info mercurypitch-perks/,
    'Backup step must capture Time Travel bookmark for mercurypitch-perks',
  )

  // Always scrubs ephemeral SQL export on exit.
  assert.match(
    backupBlock,
    /trap\s+'[^']*rm -f \/tmp\/prod-backup\.sql[^']*'\s+EXIT/,
    'Backup step must scrub /tmp/prod-backup.sql via an EXIT trap',
  )

  // Never drops the existing mercurypitch-db-backup before importing & verifying the new copy.
  const executeIdx = backupBlock.indexOf('--file=/tmp/prod-backup.sql')
  assert.notEqual(
    executeIdx,
    -1,
    'Backup step must import /tmp/prod-backup.sql into a new standby DB',
  )
  const beforeExecute = backupBlock.slice(0, executeIdx)
  assert.doesNotMatch(
    beforeExecute,
    /wrangler d1 delete\s+mercurypitch-db-backup\b/,
    'Must NEVER delete existing mercurypitch-db-backup before the new backup import succeeds',
  )

  // Prunes old backups ONLY after the new backup import + sanity query succeed.
  const afterExecute = backupBlock.slice(executeIdx)
  const verifyMatch = /SELECT COUNT\(\*\)(?:\s+AS\s+\w+)?\s+FROM users/i.exec(
    afterExecute,
  )
  assert.ok(
    verifyMatch,
    'Backup step must verify the imported standby DB before pruning older backups',
  )
  const afterVerify = afterExecute.slice(verifyMatch.index)
  assert.match(
    afterVerify,
    /old_backups=[\s\S]*wrangler d1 delete/,
    'Backup step must prune superseded standby backup DBs only after verification',
  )
})

test('deploy-db.yml applies mercurypitch-perks migrations only on prod deploys', () => {
  const workflow = readFileSync(DEPLOY_DB_WORKFLOW, 'utf8')
  const perksStepIdx = workflow.indexOf('Apply PERKS_DB migrations')
  assert.notEqual(
    perksStepIdx,
    -1,
    'Expected prod-only Apply PERKS_DB migrations step in deploy-db.yml',
  )
  const perksSection = workflow.slice(perksStepIdx, perksStepIdx + 500)
  assert.match(
    perksSection,
    /if:\s*env\.DEPLOY_ENV == 'prod'/,
    'PERKS_DB migrations must be gated strictly on prod deploys (never dev)',
  )
  assert.match(
    perksSection,
    /d1 migrations apply mercurypitch-perks --remote --env prod/,
    'PERKS_DB migrations step must apply mercurypitch-perks on prod',
  )
})
