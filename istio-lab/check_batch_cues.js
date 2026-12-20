const fs = require('fs');
const path = require('path');
const root = 'videos/standalone';
let short = [], over = [], mx = 0, tot = 0, sym = 0;
for (const d of fs.readdirSync(root).filter(x => x.startsWith('kcsa-') && x !== 'kcsa-p1-01-overview')) {
  const m = require(path.resolve(root, d, 'src/js/script.js'));
  const L = m.layoutScript({});
  tot += L.order.length;
  for (const id of L.order) {
    const c = L.cues[id];
    let w = 0;
    for (const ch of c.cap) w += /[\u4e00-\u9fff]/.test(ch) ? 1 : 0.5;
    if (w > mx) mx = w;
    const cleanCap = c.cap.replace(/`/g, '').replace(/\*/g, '');
    if (cleanCap !== c.cap) sym++;
    if (w > 30) over.push([d, id, +w.toFixed(1), c.cap]);
    if (w < 5) short.push([d, id, +w.toFixed(1), c.cap]);
  }
}
console.log('total cues', tot, 'maxw', mx, 'over30', over.length, 'short<5', short.length, 'symbol-issues', sym);
short.slice(0, 10).forEach(x => console.log('SHORT', x.join(' | ')));
over.slice(0, 6).forEach(x => console.log('OVER', x.join(' | ')));
