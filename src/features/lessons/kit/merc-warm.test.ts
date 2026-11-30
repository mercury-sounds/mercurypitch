// ============================================================
// Warm Merc tests — Tavi lit in amber, from the shader text Merc uses
// ============================================================

import { createHash } from 'node:crypto'
import { afterEach, describe, expect, it, vi } from 'vitest'
import type { MercQuality } from '@/lib/merc/constants'
import { LIGHT, LIGHT_SLOTS, QUALITY } from '@/lib/merc/constants'
import { createFakeGl, stubContext } from '@/lib/merc/fake-gl.test-fixtures'
import { mount } from '@/lib/merc/renderer'
import { fragSource } from '@/lib/merc/scene-shader'
import { asStudied } from '@/lib/merc/study-text.fixture'
import { WARM_LIGHT, WARM_LOOK } from './merc-warm'

const sha256 = (s: string): string =>
  createHash('sha256').update(s, 'utf8').digest('hex')

const QUALITIES: MercQuality[] = ['low', 'medium', 'high', 'ultra']

// Tavi's shader text as the warm swaps wrote it into the pass 4 study text,
// before the light set existed: the amber she was approved in. A change to
// the study text changes these with scene-shader.test.ts's hashes, and on
// purpose only (updated alongside scene-shader.test.ts for the D3D11
// structural refactor, pixel-verified against main in Chrome).
const WARM_APPROVED: Record<MercQuality, string> = {
  low: 'a2da312380426c5ca7d09e91c20d92bae9e9e32061da8aaefea87974ee6f0dd5',
  medium: '94376c4a2d281c5653d253a517a07f8c97158da310eafaa7f2625676141cbc15',
  high: 'f571ffbc450597bcd44e3149b6f7c833b728cf5c56d5d0a15932cd2c1dc574bc',
  ultra: 'b1c2176feba9ce5fa2a1a37d95e8887b025f57e25e6f1e57c0b0dfba5655611c',
}

afterEach(() => {
  vi.restoreAllMocks()
})

describe('the warm light', () => {
  it('lights Tavi exactly as the warm swaps wrote her shader', () => {
    for (const q of QUALITIES) {
      // Arrange
      const shipped = fragSource(QUALITY[q])

      // Act
      const lit = asStudied(shipped, WARM_LIGHT)

      // Assert
      expect(sha256(lit), q).toBe(WARM_APPROVED[q])
    }
  })

  it('turns every slot of the light from blue to amber', () => {
    // Act
    const cool = LIGHT_SLOTS.filter((slot) => {
      const [r, , b] = WARM_LIGHT[slot]
      return r <= b || WARM_LIGHT[slot] === LIGHT[slot]
    })

    // Assert
    expect(cool).toEqual([])
    expect(WARM_LOOK.light).toBe(WARM_LIGHT)
  })

  it('draws Tavi with the program Merc was compiled with, her light a uniform', () => {
    // Arrange
    const fake = createFakeGl()
    stubContext(fake.gl)
    const tavi = mount(document.createElement('div'), {
      quality: 'medium',
      capture: true,
    })
    const compiled = [...fake.sources]

    // Act
    tavi.setLook(WARM_LOOK)
    tavi.renderAt(0)

    // Assert
    expect(compiled).toHaveLength(8)
    expect(fake.sources).toEqual(compiled)
    expect(fake.vec3s.get('uLight[0]')).toEqual(
      Array.from(new Float32Array(LIGHT_SLOTS.flatMap((s) => WARM_LIGHT[s]))),
    )
    tavi.destroy()
  })
})
