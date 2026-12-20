const fs = require('fs'), vm = require('vm');
const ctx = { window: {} }; ctx.globalThis = ctx; vm.createContext(ctx);
vm.runInContext(fs.readFileSync('C:/Users/83773/ft/videos/standalone/istio/src/js/timing.zh.js', 'utf8'), ctx);
const DUR = ctx.window.DUR_ALL.zh;
const m = require('C:/Users/83773/ft/videos/standalone/istio/src/js/script.js');
const L = m.layoutScript(DUR);
const q = process.argv[2];
const words = process.argv.slice(3);
const c = L.cues[q];
if (!c) { console.log('no cue', q); process.exit(1); }
console.log(q, c.start.toFixed(2), c.end.toFixed(2), '|', c.tts);
for (const w of words) {
  const idx = c.tts.indexOf(w);
  if (idx < 0) { console.log('  MISS', w); continue; }
  let t = c.start + c.d * (idx / Math.max(1, c.tts.length));
  if (c.words) {
    let cur = 0;
    for (const [off, dur, wt] of c.words) {
      const p = c.tts.indexOf(wt, cur);
      if (p < 0) continue;
      if (p + wt.length > idx) { t = c.start + off + (idx > p ? dur * ((idx - p) / wt.length) : 0); break; }
      cur = p + wt.length;
    }
  }
  console.log(' ', w, '->', t.toFixed(2), '(+' + (t - c.start).toFixed(2) + ')');
}
