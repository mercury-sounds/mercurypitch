// ============================================================
// Merc shader tests — the quality defines and the approved GLSL text
// ============================================================

import { createHash } from 'node:crypto'
import { describe, expect, it } from 'vitest'
import type { MercQuality } from './constants'
import { LIGHT, LIGHT_SLOTS, QUALITY } from './constants'
import { POST_BLUR, POST_COMPOSITE, POST_DOWN } from './post-shaders'
import { fragSource, VERT } from './scene-shader'
import { asStudied, glslLoops, LIGHT_UNIFORM, occurrences, vec3Text, ZERO_UNIFORM, } from './study-text.fixture'

const sha256 = (s: string): string =>
  createHash('sha256').update(s, 'utf8').digest('hex')

const QUALITIES: MercQuality[] = ['low', 'medium', 'high', 'ultra']

describe('fragSource', () => {
  it("bakes each quality's samples, march budget and edge AA into the defines", () => {
    for (const q of QUALITIES) {
      // Arrange
      const { spp, steps, edgeAA } = QUALITY[q]

      // Act
      const src = fragSource(QUALITY[q])

      // Assert
      expect(src, q).toContain(
        `\n#define SPP ${spp}\n#define MAX_STEPS ${steps}\n#define EDGE_AA ${edgeAA}\n`,
      )
    }
  })

  it('writes the shape constants as five-decimal GLSL floats', () => {
    // Act
    const src = fragSource(QUALITY.high)

    // Assert
    expect(src).toContain('#define REST_H 1.22500\n')
    expect(src).toContain('#define BODY_Y0 -0.01500\n')
    expect(src).toContain('#define BULB_R vec3(0.49550, 0.37510, 0.47560)\n')
    expect(src).toContain('#define FOOT_TOE vec2(0.17365, 0.98481)\n')
    expect(src).toContain('#define EYE_VIS 0.97874\n')
    expect(src).toContain('#define GRAD_N 12\n')
  })
})

// The pass 4 study's shader text, as the owner approved it, hashed from
// merc-sdf.js. A change here changes how Merc looks. If that is the intent,
// render the before and after, get the new look approved, then update the
// hash; never update it just to make this test pass. 16 Oct: a lip roll's
// lips added (uMouth.w); while it is 0 every room draws as it did.
// D3D11 freeze fix: dead uDebug/gDbg branches removed, helper loops also
// start at uZero so ANGLE skips unrolling, and renderSample keeps one call
// site per quality branch; verified at 0/16384 pixel diff against main
// across all 8 medium poses in Chrome.
// Transparent premultiplied-alpha fix (POST_COMPOSITE): transparent stages
// (`uOpaque <= 0.5`) now mask dither on zero channels and raise `alpha` to
// `max(s.a, max(e.r, max(e.g, e.b)))` so every pixel obeys `0 <= rgb <= a <= 1`
// under strict premultiplied compositors (Windows 11 Edge / DirectComposition
// / colour-managed pipelines) while opaque stages remain 0-diff bit-for-bit.
// The scene shader is hashed as studied (study-text.fixture.ts): its loop
// starts read uZero and its light colours are uniforms set from LIGHT, which
// draws the same pixels, and nothing else may differ.
describe('approved shader text', () => {
  const APPROVED: Record<string, string> = {
    'frag low':
      '5579fb387e4a4dfdd30fb05abfb60a62e344462dd2210c2ba0b03445e7f57024',
    'frag medium':
      'dd209c8034e264f59e311f66db562ab684d120f6e818a95c171af219344ddd5f',
    'frag high':
      '68d9f26660a0a17fe94d8afca9bda0c3b3b7f2e76177719914a6c52fdfd1568b',
    'frag ultra':
      '3f4cec9e917602394f591a975d624386c321257ca3ab2bfb2fba192008ce6158',
    VERT: '5e5cb7d301ae948a9e99926a0e5e040c73c9bb146c8875e1e91c6e34d71f50af',
    POST_DOWN:
      '0e261618781791184a851201fbd76cb167a7b97abfcdd89f3a7395b8e4ce6857',
    POST_BLUR:
      '706bbad74727a74e8504ba11ceeb72ce05062c5bd1651b854ce33904a0e975d6',
    POST_COMPOSITE:
      '5dc05c8e200cbdfa193d584ba86e61571ba48dd185ed5f475e836787637853a8',
  }

  it('matches the approved pass 4 GLSL byte for byte', () => {
    // Arrange
    const sources: Record<string, string> = {
      VERT,
      POST_DOWN,
      POST_BLUR,
      POST_COMPOSITE,
    }
    for (const q of QUALITIES) {
      sources[`frag ${q}`] = asStudied(fragSource(QUALITY[q]))
    }

    // Act
    const hashes = Object.fromEntries(
      Object.entries(sources).map(([k, s]) => [k, sha256(s)]),
    )

    // Assert
    expect(hashes).toEqual(APPROVED)
  })

  it('keeps transparent composite output within valid premultiplied alpha bounds', () => {
    // Transparent stages emit floor glow and bloom where surface coverage
    // `s.a` is 0. Raising alpha to cover `e` prevents strict compositors
    // (Edge/DirectComposition) from clipping or quantising the floor puddle.
    expect(POST_COMPOSITE).toContain(
      'alpha = clamp(max(alpha, max(e.r, max(e.g, e.b))), 0.0, 1.0);',
    )
    expect(POST_COMPOSITE).toContain(
      'e = clamp(e + step(vec3(1e-6), e) * ((n - 0.5) / 255.0), vec3(0.0), vec3(1.0));',
    )
  })
})

// What draws on the distance field, or renders a whole sample.
const HEAVY_CALL = /\b(?:map3?|mapBody|calcNormal(?:Body)?|renderSample)\(/

describe('loops the compiler must keep', () => {
  it('starts every loop that calls the distance field or a sample at uZero', () => {
    for (const q of QUALITIES) {
      // Arrange
      const src = fragSource(QUALITY[q])

      // Act
      const heavy = glslLoops(src).filter((l) => HEAVY_CALL.test(l.body))

      // Assert: the helper, march, and 4/9 sample loops around the SDF.
      expect(
        heavy.map((l) => l.init),
        q,
      ).toEqual(Array.from({ length: 6 }, () => 'int i = uZero'))
      expect(occurrences(src, ZERO_UNIFORM), q).toBe(1)
    }
  })

  it('starts all guarded loops at uZero and keeps SPP == 1 single-call without uDebug', () => {
    // Arrange
    const src = fragSource(QUALITY.ultra)
    const spp1 = src.slice(
      src.indexOf('#if SPP == 1'),
      src.indexOf('#elif SPP == 4'),
    )

    // Act
    const zeroStarts = glslLoops(src).filter((l) => l.init.includes('uZero'))

    // Assert
    expect(zeroStarts).toHaveLength(16)
    expect(occurrences(src, 'uZero')).toBe(17)
    expect(occurrences(src, 'uDebug')).toBe(0)
    expect(occurrences(src, 'gDbg')).toBe(0)
    expect(occurrences(spp1, 'renderSample(')).toBe(1)
  })
})

describe('the light set', () => {
  it('reads every slot, and writes none of the colours out any more', () => {
    for (const q of QUALITIES) {
      // Arrange
      const src = fragSource(QUALITY[q])

      // Act
      const unread = LIGHT_SLOTS.filter((_, k) => !src.includes(`uLight[${k}]`))
      const written = LIGHT_SLOTS.filter((slot) =>
        src.includes(vec3Text(LIGHT[slot])),
      )

      // Assert
      expect(unread, q).toEqual([])
      expect(written, q).toEqual([])
      expect(occurrences(src, LIGHT_UNIFORM), q).toBe(1)
    }
  })

  it('declares one slot for each entry of LIGHT_SLOTS', () => {
    // Act
    const declared = LIGHT_UNIFORM.match(/uLight\[(\d+)\]/)

    // Assert
    expect(Number(declared?.[1])).toBe(LIGHT_SLOTS.length)
  })
})
