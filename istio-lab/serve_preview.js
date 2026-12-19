// 独立启动 ft 静态服务（映射 /fonts 到 assets/fonts、/vendor 到 node_modules），绑定 127.0.0.1:8777。
const path = require('path');
process.argv = [process.argv[0], 'serve', path.resolve('C:/Users/83773/ft/videos/standalone/istio'), '--lang', 'zh'];
const { startServer } = require('C:/Users/83773/ft/kit/tools/lib');
startServer(8777, '127.0.0.1').then(({ server }) => {
  server.on('close', () => process.exit(0));
  console.log('preview server on http://127.0.0.1:8777/preview.html?lang=zh');
}).catch((e) => { console.error(e); process.exit(1); });
