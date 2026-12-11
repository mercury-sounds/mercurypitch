// the pass's sphere frame by frame (S1 is film time): r, place, k, cover, the specular h, the falloff's e, blur
const sid = 's01-cold-open', pr = window.__sceneProbe[sid], ap = pr.ap, rows = []
for (let f = 0; f <= 54; f++) {
  const t = 39.85 + f / 60
  window.__timelines[sid].seek(t, false)
  await new Promise((r) => requestAnimationFrame(() => r()))
  if (!ap.on(t)) { rows.push({ t: +t.toFixed(3), off: 1 }); continue }
  const r = ap.r(t), [x, y] = ap.xy(t)
  const st = ap.sphere.draw({ x, y, r, T: t })
  rows.push({ t: +t.toFixed(3), r: +r.toFixed(1), x: +x.toFixed(1), y: +y.toFixed(1), k: +st.k.toFixed(3), c: +st.cover.toFixed(3), h: +st.h.toFixed(3), e: +st.e.toFixed(3), blur: +st.blur.toFixed(1), m: +st.m.toFixed(2) })
}
return rows
