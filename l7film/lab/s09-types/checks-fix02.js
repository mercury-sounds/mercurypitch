// fix pass 02 (LEAD-ANSWERS 166): each band's box and lit fill, the bare column, the D4 line, the card's alpha
window.__checks = (t, p) => {
  const rows = [{ name: 'card a', got: parseFloat(p.card.g.getAttribute('opacity')) || 0 },
    { name: 'bare a', got: parseFloat(p.bare.getAttribute('opacity') ?? '1') }, { name: 'line a', got: parseFloat(p.ovl.getAttribute('opacity') ?? '1') },
    { name: 'line x2', got: parseFloat(p.ovl.getAttribute('x2')) }, { name: 'line y', got: parseFloat(p.ovl.getAttribute('y1')) }]
  p.bd.el.sides.forEach((s, i) => {
    const a = s[0].getBoundingClientRect(), b = s[1].getBoundingClientRect(), g = s[0].closest('g')
    const vis = g ? getComputedStyle(g).display !== 'none' && parseFloat(g.getAttribute('opacity') ?? '1') : 1
    rows.push({ name: `band ${i}`, got: `${(a.x + a.width / 2).toFixed(2)},${(b.x + b.width / 2).toFixed(2)},${a.y.toFixed(2)},${(a.y + a.height).toFixed(2)},a${(+vis).toFixed(3)}` })
  })
  return rows
}
