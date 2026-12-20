// 独立启动 ft 静态服务（/fonts、/vendor 映射），给 KCSA 首组讲解预览用，绑定 127.0.0.1:8781。
const path = require('path');
process.argv = [process.argv[0], 'serve', path.resolve('C:/Users/83773/ft/videos/standalone/kcsa-p1-01-overview'), '--lang', 'zh'];
const { startServer } = require('C:/Users/83773/ft/kit/tools/lib');
startServer(8781, '127.0.0.1').then(({ server }) => {
  server.on('close', () => process.exit(0));
  console.log('preview server on http://127.0.0.1:8781/preview.html?lang=zh');
}).catch((e) => { console.error(e); process.exit(1); });
