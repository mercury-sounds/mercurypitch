// S2's opening frame by frame: the sphere (its body's circle, or the title bead once it has handed over) and each
// note's ink box on screen; the gap is the box's distance from the circle less its radius
const sid = 's02-title', pr = window.__sceneProbe[sid], rows = []
for (let f = 18; f <= 45; f++) {
  const t = f / 60
  window.__timelines[sid].seek(t, false)
  await new Promise((r) => requestAnimationFrame(() => r()))
  const b = pr.sphere.body
  let c = null
  if (b.getAttribute('opacity') === '1.000' && b.closest('g').getAttribute('display') !== 'none') c = { x: +b.getAttribute('cx'), y: +b.getAttribute('cy'), r: +b.getAttribute('r') }
  else {
    // the chart's bead the sphere hands over to, or the title's own once it has landed: its core's circle
    const cores = [pr.sphere.bead.core, pr.title.bead.core].map((e) => e.getBoundingClientRect()).filter((q) => q.width > 0.5)
    const bb = cores[0]
    c = { x: bb.x + bb.width / 2, y: bb.y + bb.height / 2, r: bb.width / 2, bead: 1 }
  }
  const row = { t: +(40.7 + t).toFixed(3), r: +c.r.toFixed(1) }
  pr.title.notes.forEach((n, k) => {
    const a = +n.outer.getAttribute('opacity')
    if (a <= 0.001) { row['n' + (k + 1)] = '-'; return }
    const q = n.outer.getBoundingClientRect()
    const dx = Math.max(q.left - c.x, 0, c.x - q.right), dy = Math.max(q.top - c.y, 0, c.y - q.bottom)
    row['n' + (k + 1)] = +(Math.hypot(dx, dy) - c.r).toFixed(1)
  })
  rows.push(row)
}
return rows
