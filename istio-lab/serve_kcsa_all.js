// 多项目预览服务：一次托管全部 KCSA 题组项目的网页预览（127.0.0.1:8782）
// 访问 / 看目录；每个项目在 /p/<slug>/preview.html?lang=zh
const http = require('http');
const fs = require('fs');
const path = require('path');

const ROOT = 'C:/Users/83773/ft/videos/standalone';
const FONTS = 'C:/Users/83773/ft/assets/fonts';
const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'application/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.mp3': 'audio/mpeg', '.wav': 'audio/wav', '.ttf': 'font/ttf', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp',
};

function slugs() {
  return fs.readdirSync(ROOT).filter((d) => d.startsWith('kcsa-') && fs.existsSync(path.join(ROOT, d, 'src', 'preview.html'))).sort();
}

function resolveIn(slug, rest) {
  const dir = path.join(ROOT, slug);
  if (rest.startsWith('audio/')) return path.join(dir, rest);
  if (rest.startsWith('cover/')) return path.join(dir, rest);
  if (rest === 'project.json') return path.join(dir, 'project.json');
  return path.join(dir, 'src', rest);
}

const server = http.createServer((req, res) => {
  const u = decodeURIComponent((req.url || '/').split('?')[0]);
  try {
    if (u === '/' || u === '/index.html') {
      const list = slugs();
      const rows = list.map((s) => {
        const t = (() => { try { const p = JSON.parse(fs.readFileSync(path.join(ROOT, s, 'project.json'), 'utf8')); return (p.title && (p.title.zh || p.title)) || s; } catch (e) { return s; } })();
        return `<li><a href="/p/${s}/preview.html?lang=zh">${t} — ${s}</a></li>`;
      }).join('\n');
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
      res.end(`<!doctype html><meta charset="utf-8"><title>KCSA 章节题组预览</title><style>body{font:16px/1.8 system-ui;padding:24px}li{margin:4px 0}</style><h1>KCSA 章节题组讲解 · 网页预览（${list.length} 组）</h1><p>点击进入播放器：空格播放/暂停，底部章节按钮跳转。未渲染的组也可在此预览。</p><ul>${rows}</ul>`);
      return;
    }
    if (u.startsWith('/fonts/')) {
      const f = path.join(FONTS, u.slice(7));
      const buf = fs.readFileSync(f);
      res.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream' });
      res.end(buf);
      return;
    }
    const m = u.match(/^\/p\/([^/]+)\/(.*)$/);
    if (m) {
      const slug = m[1];
      if (!slugs().includes(slug)) { res.writeHead(404); res.end('no project'); return; }
      const rest = m[2] || 'preview.html';
      const f = resolveIn(slug, rest);
      if (!f.startsWith(path.join(ROOT, slug))) { res.writeHead(403); res.end(); return; }
      const buf = fs.readFileSync(f);
      res.writeHead(200, { 'Content-Type': MIME[path.extname(f).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-store' });
      res.end(buf);
      return;
    }
    res.writeHead(404); res.end('not found');
  } catch (e) {
    res.writeHead(404); res.end('not found');
  }
});
server.listen(8782, '127.0.0.1', () => console.log('KCSA all previews: http://127.0.0.1:8782/'));
