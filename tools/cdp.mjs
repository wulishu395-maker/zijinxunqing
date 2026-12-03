// 通过 Chrome DevTools Protocol 真实驱动游戏页面：截图 / 按键 / 读取状态
import { writeFileSync } from 'node:fs';

const PORT = 9222;
const BASE = `http://127.0.0.1:${PORT}`;

async function newTarget(url) {
  const r = await fetch(`${BASE}/json/new?${encodeURIComponent(url)}`, { method: 'PUT' });
  return await r.json();
}

function connect(wsUrl) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(wsUrl);
    let id = 0;
    const pending = new Map();
    ws.addEventListener('open', () => resolve(api));
    ws.addEventListener('error', reject);
    ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && pending.has(msg.id)) {
        const { res, rej } = pending.get(msg.id);
        pending.delete(msg.id);
        msg.error ? rej(new Error(JSON.stringify(msg.error))) : res(msg.result);
      }
    });
    const api = {
      send(method, params = {}) {
        return new Promise((res, rej) => {
          const mid = ++id;
          pending.set(mid, { res, rej });
          ws.send(JSON.stringify({ id: mid, method, params }));
        });
      },
      close() { ws.close(); },
    };
  });
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function main() {
  const args = process.argv.slice(2);
  const url = args[0];
  const out = args[1] || 'shot.png';
  const waitMs = parseInt(args[2] || '2500', 10);
  const script = args[3] || '';

  const t = await newTarget('about:blank');
  const cdp = await connect(t.webSocketDebuggerUrl);
  await cdp.send('Page.enable');
  await cdp.send('Runtime.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', {
    width: 1280, height: 760, deviceScaleFactor: 1, mobile: false,
  });
  await cdp.send('Page.navigate', { url });
  await sleep(waitMs);

  if (script) {
    const r = await cdp.send('Runtime.evaluate', { expression: script, awaitPromise: true, returnByValue: true });
    console.log('EVAL', JSON.stringify(r.result?.value ?? r.result));
  }

  const shot = await cdp.send('Page.captureScreenshot', { format: 'png' });
  writeFileSync(out, Buffer.from(shot.data, 'base64'));
  console.log('saved', out);
  cdp.close();
}

main().catch((e) => { console.error('ERR', e.message); process.exit(1); });
