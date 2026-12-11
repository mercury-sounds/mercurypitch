// ============================================================
// The checks on a bundle's third-party notices file
// ============================================================
//
// scripts/assert-bundle.mjs runs these over every bundle root it checks (the
// build's dist, and the Android copy cap sync left). The file is written by
// scripts/third-party-notices.mjs during the build; these read only what
// shipped: the file is there and parses, every entry opens a text or (for
// proprietary software) its terms, every MPL-2.0 entry links its source,
// every shipped file that an entry in third-party/entries.mjs covers has
// that entry, and the owner's parts of the app's notice hold answers, not
// stand-ins. Each check is { ok, label, fix }, the shape assert-bundle
// records.

import { existsSync, readFileSync } from 'node:fs'
import { join } from 'node:path'
import { ENTRIES } from '../third-party/entries.mjs'

const FILE = 'third-party-notices.json'

/** What a stand-in for an owner's answer looks like. */
const STAND_IN = /^\s*$|<[^>]*>|\{[^}]*\}|\bTODO\b|\bTBD\b|\bplaceholder\b/i

/**
 * @typedef {{ ok: boolean, label: string, fix: string }} Check
 */

/**
 * @param {string} root  a bundle root
 * @param {{ entries?: import('../third-party/entries.mjs').Entry[], synced?: boolean }} [options]
 * @returns {Check[]}
 */
export function noticesChecks(
  root,
  { entries = ENTRIES, synced = false } = {},
) {
  const path = join(root, FILE)
  /** @type {any} */
  let notices
  try {
    notices = JSON.parse(readFileSync(path, 'utf8'))
  } catch {
    notices = undefined
  }
  if (!Array.isArray(notices?.entries)) {
    return [
      {
        ok: false,
        label: `${FILE} is in the bundle`,
        fix: `${path} is missing or not JSON. vite.config.ts writes it through thirdPartyNotices() (scripts/third-party-notices.mjs); rebuild with the native config${synced ? ', then cap sync' : ''}.`,
      },
    ]
  }

  /** @type {{ id: string, license?: string, openSource?: boolean, terms?: string, source?: string, texts?: string[] }[]} */
  const listed = notices.entries
  const texts = /** @type {Record<string, unknown>} */ (notices.texts ?? {})
  const https = (/** @type {unknown} */ url) =>
    typeof url === 'string' && url.startsWith('https://')

  const textless = listed
    .filter((entry) =>
      entry.openSource === false
        ? !https(entry.terms)
        : (entry.texts ?? []).length === 0 ||
          (entry.texts ?? []).some(
            (id) => typeof texts[id] !== 'string' || texts[id] === '',
          ),
    )
    .map((entry) => entry.id)

  const sourceless = listed
    .filter((entry) => entry.license === 'MPL-2.0' && !https(entry.source))
    .map((entry) => entry.id)

  const ids = new Set(listed.map((entry) => entry.id))
  const uncovered = entries
    .filter(
      (entry) =>
        (entry.when?.file ?? []).some((file) => existsSync(join(root, file))) &&
        !ids.has(entry.id),
    )
    .map((entry) => entry.id)

  const standIns = Object.entries(
    /** @type {Record<string, unknown>} */ (notices.app ?? {}),
  )
    .filter(([, value]) => typeof value !== 'string' || STAND_IN.test(value))
    .map(([key]) => key)

  return [
    { ok: true, label: `${FILE} is in the bundle`, fix: '' },
    {
      ok: textless.length === 0,
      label: 'every notices entry opens a text or its terms',
      fix: `No text (or, for proprietary software, no https terms page) for ${textless.join(', ')}. Its texts in third-party/entries.mjs, or the package's license files, did not reach the list.`,
    },
    {
      ok: sourceless.length === 0,
      label: 'every MPL-2.0 entry links to its source',
      fix: `${sourceless.join(', ')} ${sourceless.length === 1 ? 'has' : 'have'} no https source link. MPL 2.0 section 3.2(a) asks that recipients learn where the source is; give the entry a source in third-party/entries.mjs.`,
    },
    {
      ok: uncovered.length === 0,
      label: 'every shipped file third-party/entries.mjs covers has its entry',
      fix: `The bundle ships a file named in the \`when.file\` of ${uncovered.join(', ')}, and the list leaves ${uncovered.length === 1 ? 'it' : 'them'} out. A stale list${synced ? ' that cap sync did not overwrite' : ''}, or a plugin that did not see the file: rebuild.`,
    },
    {
      ok: standIns.length === 0,
      label: "the app's own notice holds only answers",
      fix: `The app notice's ${standIns.join(', ')} ${standIns.length === 1 ? 'is' : 'are'} empty or a stand-in. A part the owner has not given stays out of APP_NOTICE in third-party/entries.mjs.`,
    },
  ]
}
