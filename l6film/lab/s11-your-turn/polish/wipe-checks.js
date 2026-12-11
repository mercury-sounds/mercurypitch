// scenes: s11-your-turn
// Group D polish, second set (LEAD-ANSWERS 134): the wipes' schedule as the scene worked it out (a dump).
// node lab/s11-your-turn/polish/geom.mjs s11-your-turn wipe-checks.js
;(function () {
  window.__probe = {
    async run(seek) {
      const S = 's11-your-turn', Q = window.__sceneProbe[S], A = Q.at, rows = []
      await seek(S, 1)
      const w = Q.wipes, f = (o) => Object.entries(o).map(([k, v]) => `${k} ${v.toFixed(3)}`).join(', ')
      for (const [name, W, t0s] of [['W1 (401.50, 434.00)', w.W1, [A.DOCF1, A.DOCF2]], ['W2 (416.00)', w.W2, [A.LEAVE]]]) {
        rows.push({ name: `${name}: front y ${W.Y0.toFixed(1)} to ${W.Y1.toFixed(1)}; out starts: ${f(W.o)}`, got: 0, want: 0 })
        rows.push({ name: `${name}: in starts: ${f(W.n)}; last landed +${W.end.toFixed(3)}; last out gone +${W.outEnd.toFixed(3)}; t0 ${t0s.map((x) => (L.scene(S).start + x).toFixed(3)).join(' ')}`, got: 0, want: 0 })
      }
      rows.push({ name: `GLIDE0 ${(L.scene(S).start + w.GLIDE0).toFixed(3)}`, got: 0, want: 0 })
      return rows
    },
  }
})()
