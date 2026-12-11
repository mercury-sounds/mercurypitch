// S3's second start frame by frame: the arrow's ink (its paths' box, plus the round cap) against each bead's circle
// (the line's first bead and the second start, each its core's r 20, scaled by its pulse and the camera)
const sid = 's03-promise', pr = window.__sceneProbe[sid], rows = []
const circ = (el) => { const q = el.getBoundingClientRect(); return { x: q.x + q.width / 2, y: q.y + q.height / 2, r: q.width / 2 } }
for (let f = 0; f <= 50; f++) {
  const t = 7.65 + f / 60
  window.__timelines[sid].seek(t, false)
  await new Promise((r) => requestAnimationFrame(() => r()))
  const a = +pr.arrow.g.getAttribute('opacity')
  const s = pr.cam.scale(t), cap = 0.75 * s
  const b1 = circ(pr.ch.lines.line.beads[0].b.core), b2 = circ(pr.ch.lines.second.beads[0].b.core)
  const row = { t: +(44.3 + t).toFixed(3), s: +s.toFixed(4), r1: +b1.r.toFixed(2), r2: +b2.r.toFixed(2) }
  if (a > 0.001) {
    const boxes = [pr.arrow.shaft, pr.arrow.tip].filter((e) => e.getAttribute('d')).map((e) => e.getBoundingClientRect())
    const top = Math.min(...boxes.map((q) => q.top)) - cap, bottom = Math.max(...boxes.map((q) => q.bottom)) + cap
    row.toSecond = +(top - (b2.y + b2.r)).toFixed(2)
    row.toFirst = +((b1.y - b1.r) - bottom).toFixed(2)
    row.a = a
  } else row.arrow = 'none'
  rows.push(row)
}
return rows
