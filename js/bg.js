/* ==========================================================
   bg.js · 程序化背景（多层视差 + 像素风建筑）
   依赖：全局 BG，无第三方库
   ========================================================== */
const BG = (() => {
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, t) => a + (b - a) * t;

  /* ---------- 颜色工具 ---------- */
  function hex2rgb(h) {
    h = h.replace('#', '');
    if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    return [parseInt(h.slice(0, 2), 16), parseInt(h.slice(2, 4), 16), parseInt(h.slice(4, 6), 16)];
  }
  function rgb2css(r, g, b, a) {
    r = Math.round(clamp(r, 0, 255)); g = Math.round(clamp(g, 0, 255)); b = Math.round(clamp(b, 0, 255));
    return a === undefined ? `rgb(${r},${g},${b})` : `rgba(${r},${g},${b},${a})`;
  }
  function mix(c1, c2, t) {
    const a = hex2rgb(c1), b = hex2rgb(c2);
    return rgb2css(lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t));
  }

  function cv(w, h) {
    const c = document.createElement('canvas');
    c.width = w; c.height = h;
    const g = c.getContext('2d');
    g.imageSmoothingEnabled = false;
    return [c, g];
  }
  function ctxEllipse(g, cx, cy, rx, ry, col) {
    g.fillStyle = col;
    g.beginPath();
    for (let y = -ry; y <= ry; y++) {
      const k = 1 - (y * y) / (ry * ry);
      if (k <= 0) continue;
      const w = Math.sqrt(k) * rx;
      g.fillRect(Math.round(cx - w), Math.round(cy + y), Math.round(w * 2), 1);
    }
  }

  function box(g, x, y, w, h, col) {
    if (w <= 0 || h <= 0) return;
    g.fillStyle = col;
    g.fillRect(Math.round(x), Math.round(y), Math.round(w), Math.round(h));
  }

  /* ==========================================================
     屋顶：梯形像素剪影（硬边，无抗锯齿）
     cx 中心, top 顶, w 檐口宽, h 高
     ========================================================== */
  function poly(g, pts, col) {
    g.fillStyle = col;
    g.beginPath();
    g.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length; i++) g.lineTo(pts[i][0], pts[i][1]);
    g.closePath();
    g.fill();
  }

  function roofSil(g, cx, top, w, h, col, opt = {}) {
    const ridgeK = opt.ridgeK ?? 0.46;   // 正脊宽度占比
    const curve = opt.curve ?? 1.75;     // 凹曲程度
    const eave = opt.eave ?? 3;
    const rows = Math.max(2, Math.round(h));
    const bot = top + rows;
    for (let i = 0; i < rows; i++) {
      const t = i / (rows - 1);
      const half = (w / 2) * (ridgeK + (1 - ridgeK) * Math.pow(t, curve));
      box(g, cx - half, top + i, half * 2, 1, col);
    }
    // 檐口加厚（向外多出 1~2px）
    if (opt.eaveCol) {
      box(g, cx - w / 2 - 1, bot - 3, w + 2, 3, opt.eaveCol);
      box(g, cx - w / 2 - 1, bot - 3, w + 2, 1, opt.eaveHi || opt.eaveCol);
      box(g, cx - w / 2 - 1, bot - 1, w + 2, 1, opt.eaveDark || 'rgba(60,34,10,0.35)');
    }
    // 翘角
    if (eave > 0) {
      for (let k = 0; k < eave; k++) {
        const yy = bot - 3 - k;
        box(g, cx - w / 2 - 2 - k, yy, 2, 1, opt.eaveCol || col);
        box(g, cx + w / 2 + k, yy, 2, 1, opt.eaveCol || col);
      }
      box(g, cx - w / 2 - eave - 2, bot - 3 - eave, eave + 2, 1, opt.eaveCol || col);
      box(g, cx + w / 2 + 1, bot - 3 - eave, eave + 2, 1, opt.eaveCol || col);
    }
    // 正脊
    if (opt.ridge !== false) {
      const rw = w * ridgeK;
      box(g, cx - rw / 2 - 1, top - 2, rw + 2, 2, opt.ridgeCol || col);
      box(g, cx - rw / 2 - 1, top - 2, rw + 2, 1, opt.ridgeHi || opt.ridgeCol || col);
      if (opt.ornament) {
        box(g, cx - rw / 2 - 3, top - 5, 3, 5, opt.ridgeCol || col);
        box(g, cx + rw / 2, top - 5, 3, 5, opt.ridgeCol || col);
        box(g, cx - rw / 2 - 3, top - 5, 3, 1, opt.ridgeHi || opt.ridgeCol || col);
        box(g, cx + rw / 2, top - 5, 3, 1, opt.ridgeHi || opt.ridgeCol || col);
      }
    }
  }

  /* 瓦垄 */
  function tileLines(g, cx, top, w, h, col, step = 4) {
    const rows = Math.round(h);
    for (let i = 1; i < w / step; i++) {
      const x = cx - w / 2 + i * step;
      for (let y = 0; y < rows; y++) {
        const t = y / (rows - 1 || 1);
        const half = (w / 2) * (0.46 + 0.54 * Math.pow(t, 1.75));
        if (Math.abs(x - cx) > half - 1) continue;
        g.fillStyle = col;
        g.fillRect(Math.round(x), Math.round(top + y), 1, 1);
      }
    }
  }

  /* 古柏（侧柏）：柱状、层层叠叠 */
  function cypress(g, x, baseY, h, colDark, colMid, colLight) {
    const w = Math.max(6, Math.round(h * 0.21));
    // 树干
    box(g, x - 1, baseY - h * 0.16, 2, h * 0.16, '#42332a');
    const layers = Math.max(7, Math.round(h / 4.2));
    const ph = (h * 0.86) / layers;
    for (let i = 0; i < layers; i++) {
      const t = i / (layers - 1 || 1);            // 0 底 → 1 顶
      const ww = w * (1 - Math.pow(t, 1.25) * 0.82);
      const yy = baseY - h * 0.14 - (i + 1) * ph;
      const jx = ((i * 47) % 5 - 2) * 0.5;        // 轻微错位
      const cx = x + jx;
      // 枝团：左右不对称，避免锥形
      const lw = ww * (0.9 + ((i * 7) % 3) * 0.12);
      const rw = ww * (0.9 + ((i * 5) % 3) * 0.12);
      box(g, cx - lw, yy, lw + rw, ph * 1.15, colDark);
      box(g, cx - lw, yy, lw * 0.85, ph * 0.75, colMid);
      box(g, cx - lw * 0.6, yy + 1, lw * 0.45, ph * 0.45, colLight);
      // 右侧背光
      box(g, cx + rw * 0.45, yy + ph * 0.2, rw * 0.55, ph * 0.8, 'rgba(12,26,20,0.35)');
      // 破碎轮廓
      if (i % 2 === 0) {
        box(g, cx - lw - 1, yy + ph * 0.15, 1, ph * 0.55, colMid);
        box(g, cx + rw, yy + ph * 0.35, 1, ph * 0.5, colDark);
      }
    }
    // 树尖
    box(g, x - 1, baseY - h - 1, 2, 3, colMid);
    box(g, x - 1, baseY - h - 1, 1, 2, colLight);
  }

  /* 小塔（远景） */
  function pagoda(g, cx, baseY, h, col, colDark) {
    const tiers = 5;
    const bodyW = h * 0.26;
    box(g, cx - bodyW / 2, baseY - h * 0.28, bodyW, h * 0.28, col);
    for (let i = 0; i < tiers; i++) {
      const t = i / (tiers - 1);
      const yy = baseY - h * 0.26 - t * h * 0.62;
      const ww = bodyW * lerp(1.55, 0.7, t);
      roofSil(g, cx, yy - 4, ww, 4, colDark, { ridge: false, eave: 2, ridgeK: 0.5 });
      box(g, cx - bodyW * 0.28, yy - 12, bodyW * 0.56, 8, col);
    }
    box(g, cx - 1, baseY - h, 2, h * 0.16, colDark);
  }

  /* ==========================================================
     天空
     ========================================================== */
  function drawSky(g, w, h, camY, theme) {
    const off = clamp(-camY / 700, 0, 0.45);   // 升高时露出更高的天色
    const stops = theme === 'temple'
      ? [[0, '#2f6f9e'], [0.30, '#5fa2c9'], [0.56, '#9dcfe2'], [0.76, '#d6e9e6'], [0.90, '#f0e2c6'], [1, '#f7d7a6']]
      : [[0, '#31699c'], [0.28, '#5a97c4'], [0.54, '#96c8de'], [0.75, '#d2e6e6'], [0.90, '#efdcc0'], [1, '#f8d3a2']];
    const grad = g.createLinearGradient(0, -h * off, 0, h * (1 - off * 0.5));
    for (const [p, c] of stops) grad.addColorStop(clamp(p, 0, 1), c);
    g.fillStyle = grad;
    g.fillRect(0, 0, w, h);

    // 太阳
    const sx = w * 0.74, sy = h * 0.26 - camY * 0.06;
    const rg = g.createRadialGradient(sx, sy, 0, sx, sy, 92);
    rg.addColorStop(0, 'rgba(255,250,224,0.85)');
    rg.addColorStop(0.22, 'rgba(255,242,200,0.36)');
    rg.addColorStop(0.60, 'rgba(255,232,180,0.12)');
    rg.addColorStop(1, 'rgba(255,226,170,0)');
    g.fillStyle = rg;
    g.fillRect(sx - 92, sy - 92, 184, 184);
    // 日轮
    g.fillStyle = 'rgba(255,252,235,0.85)';
    g.beginPath();
    g.arc(sx, sy, 9, 0, Math.PI * 2);
    g.fill();

  }

  /* 云：程序化柔软块 */
  function cloudShape(g, x, y, s, alpha) {
    const puffs = [[0, 0, 26], [14, -6, 20], [30, 2, 16], [-14, 3, 16], [8, 5, 22]];
    g.fillStyle = `rgba(255,255,255,${alpha})`;
    for (const [dx, dy, r] of puffs) {
      g.beginPath();
      g.arc(x + dx * s, y + dy * s, r * s, 0, Math.PI * 2);
      g.fill();
    }
    g.fillStyle = `rgba(216,232,244,${alpha * 0.65})`;
    for (const [dx, dy, r] of puffs) {
      g.beginPath();
      g.arc(x + dx * s, y + dy * s + r * s * 0.45, r * s * 0.7, 0, Math.PI * 2);
      g.fill();
    }
  }

  function drawClouds(g, cam, camY, t, w, theme) {
    const drift = t * 5;
    const seed = [[40, 30, 0.34], [180, 18, 0.44], [330, 42, 0.28], [470, 24, 0.38], [620, 38, 0.30], [780, 16, 0.46], [930, 40, 0.32], [1080, 26, 0.40]];
    for (const [bx, by, s] of seed) {
      const period = 1250;
      const x = ((bx - cam * 0.12 + drift) % period + period) % period - 80;
      const y = by - camY * 0.10;
      cloudShape(g, x, y, s, 0.86);
    }
  }

  /* 飞鸟 */
  function drawBirds(g, cam, camY, t, w) {
    for (let i = 0; i < 4; i++) {
      const period = 900;
      const x = ((i * 233 - cam * 0.14 + t * 12) % period + period) % period - 40;
      const y = 46 + i * 9 + Math.sin(t * 1.4 + i) * 5 - camY * 0.10;
      const flap = Math.sin(t * 7 + i * 1.7) > 0;
      g.fillStyle = 'rgba(70,86,104,0.55)';
      g.fillRect(Math.round(x), Math.round(y), 1, 1);
      if (flap) {
        g.fillRect(Math.round(x) - 2, Math.round(y) - 1, 2, 1);
        g.fillRect(Math.round(x) + 1, Math.round(y) - 1, 2, 1);
      } else {
        g.fillRect(Math.round(x) - 2, Math.round(y) + 1, 2, 1);
        g.fillRect(Math.round(x) + 1, Math.round(y) + 1, 2, 1);
      }
    }
  }

  /* ==========================================================
     远山（山脊 y≈100..150，下方渐隐成雾）
     ========================================================== */
  function buildMountains(theme) {
    const W = 1024, H = 360;
    const [c, g] = cv(W, H);
    const far = theme === 'temple' ? '#adc6d6' : '#a9c3d6';
    const near = theme === 'temple' ? '#93b0c4' : '#8fa9bf';

    for (let x = 0; x < W; x++) {
      const y = 112 + Math.sin(x / 160) * 13 + Math.sin(x / 63 + 1.7) * 6 + Math.sin(x / 27 + 0.4) * 2;
      box(g, x, y, 1, H - y, far);
    }
    for (let x = 0; x < W; x++) {
      const y = 128 + Math.sin(x / 92 + 2.2) * 10 + Math.sin(x / 41 + 0.9) * 4 + Math.sin(x / 17) * 1.4;
      box(g, x, y, 1, H - y, near);
    }
    for (let x = 0; x < W; x++) {
      const y = 112 + Math.sin(x / 160) * 13 + Math.sin(x / 63 + 1.7) * 6;
      if (Math.sin(x / 29 + 1) > 0.72) box(g, x, y, 1, 2, 'rgba(255,255,255,0.25)');
    }
    // 第三重山脊（更近、更深）
    for (let x = 0; x < W; x++) {
      const y = 146 + Math.sin(x / 58 + 0.6) * 7 + Math.sin(x / 23 + 2.1) * 2.2;
      box(g, x, y, 1, H - y, theme === 'temple' ? '#86a4ba' : '#83a0b8');
    }
    const hz = g.createLinearGradient(0, 140, 0, 232);
    hz.addColorStop(0, 'rgba(226,240,246,0)');
    hz.addColorStop(0.5, 'rgba(226,240,246,0.44)');
    hz.addColorStop(1, 'rgba(232,242,247,0.80)');
    g.fillStyle = hz;
    g.fillRect(0, 140, W, H - 140);
    return c;
  }

  /* ==========================================================
     远景城郭（屋脊 y≈70..150，压向天色）
     ========================================================== */
  function buildCity(theme) {
    const W = 1024, H = 360;
    const [c, g] = cv(W, H);
    const base = 152;

    if (theme === 'temple') {
      for (const cx of [200, 690]) {
        for (let i = 0; i < 3; i++) {
          const t = i / 2;
          const yy = 96 + i * 17;
          const ww = lerp(104, 66, t);
          roofSil(g, cx, yy, ww, 10, '#9fb8ca', { ridge: false, eave: 2, ridgeK: 0.48 });
          box(g, cx - ww * 0.22, yy + 9, ww * 0.44, 8, '#aec4d4');
        }
        box(g, cx - 2, 90, 4, 8, '#9fb8ca');
        box(g, cx - 34, 148, 68, 8, '#b4c8d6');
      }
      for (let i = 0; i < 18; i++) {
        const x = 12 + i * 58 + ((i * 37) % 15);
        cypress(g, x, 156, 34 + (i % 4) * 5, '#93a9ba', '#9db2c2', '#a8bcca');
      }
    } else {
      const layout = [[50, 104, 86], [150, 96, 74], [250, 108, 92], [350, 98, 78], [450, 106, 96], [550, 94, 82], [650, 104, 90], [750, 98, 76], [850, 108, 94], [950, 96, 80]];
      for (const [cx, top, ww] of layout) {
        const h = Math.round(ww * 0.24);
        box(g, cx - ww * 0.32, base - 12, ww * 0.64, 24, '#a6bdcd');
        roofSil(g, cx, top, ww, h, '#96b1c5', { eave: 3, ridgeK: 0.6, eaveCol: '#8ba7bc' });
        roofSil(g, cx, top + h + 5, ww * 0.76, Math.round(h * 0.66), '#9db6c9', { eave: 2, ridgeK: 0.62 });
      }
      pagoda(g, 600, base - 6, 84, '#a9bfcf', '#96b1c5');
      box(g, 0, base - 14, W, 22, '#aac1cf');
      for (let x = 0; x < W; x += 15) box(g, x, base - 18, 9, 4, '#a2bac9');
    }

    g.globalCompositeOperation = 'source-atop';
    g.fillStyle = 'rgba(186,215,232,0.52)';
    g.fillRect(0, 0, W, H);
    g.globalCompositeOperation = 'source-over';
    return c;
  }

  /* ==========================================================
     远景：太和殿 / 祈年殿剪影（压得很淡，只做层次）
     ========================================================== */
  function buildFar(theme) {
    const W = 1024, H = 360;
    const [c, g] = cv(W, H);
    const base = 186;

    if (theme === 'temple') {
      // 柏树林带
      for (let i = 0; i < 30; i++) {
        cypress(g, 16 + i * 35, base - 2, 26 + ((i * 5) % 4) * 4, '#7b98ad', '#87a3b8', '#93aec1');
      }
      for (const cx of [200, 720]) {
        // 三层台基
        box(g, cx - 92, base - 8, 184, 10, '#b3c4d3');
        box(g, cx - 92, base - 8, 184, 1, '#c8d6e1');
        box(g, cx - 78, base - 16, 156, 9, '#a9bbc9');
        box(g, cx - 64, base - 23, 128, 8, '#a1b2c1');
        // 三重蓝瓦（下大上小）
        for (let i = 0; i < 3; i++) {
          const t = i / 2;
          const ww = lerp(126, 72, t);
          const yy = base - 40 - i * 16;
          box(g, cx - ww * 0.27, yy + 8, ww * 0.54, 9, '#b08a84');
          for (let k = 0; k < 5; k++) box(g, cx - ww * 0.24 + k * ww * 0.11, yy + 10, 1, 7, 'rgba(120,84,82,0.45)');
          roofSil(g, cx, yy, ww, 9, '#5f83ad', { eave: 3, ridgeK: 0.34, curve: 1.6, eaveCol: '#4f7099', ridgeCol: '#7195bd' });
        }
        box(g, cx - 2, base - 90, 4, 12, '#87a2be');
        box(g, cx - 5, base - 94, 10, 5, '#c6d3df');
      }
      // 坛墙
      box(g, 0, base - 6, W, 9, '#aec0cd');
      box(g, 0, base - 6, W, 1, '#c4d3de');
      for (let x = 0; x < W; x += 24) box(g, x, base - 9, 12, 4, '#bccbd7');
    } else {
      // 远处宫墙 + 柏树
      box(g, 0, base - 4, W, 8, '#bccbd7');
      box(g, 0, base - 4, W, 1, '#cfdae2');
      for (let x = 0; x < W; x += 20) box(g, x, base - 7, 10, 3, '#c6d3dd');
      for (let i = 0; i < 24; i++) {
        const x = 14 + i * 43 + ((i * 13) % 11);
        if (Math.abs(x - 230) < 120 || Math.abs(x - 760) < 120) continue;
        cypress(g, x, base - 6, 24 + ((i * 7) % 4) * 4, '#8ca7ba', '#97b1c3', '#a3bbcb');
      }
      // 三座大殿（中间最高，两侧稍小）
      const halls = [[230, 1.0], [760, 1.0], [500, 0.62]];
      for (const [cx, sc] of halls) {
        const bodyW = Math.round(132 * sc);
        const terW = Math.round(208 * sc);
        // 三层汉白玉台基
        box(g, cx - terW / 2, base - 9, terW, 11, '#bccbd7');
        box(g, cx - terW / 2, base - 9, terW, 1, '#d0dce5');
        box(g, cx - terW * 0.43, base - 17, terW * 0.86, 9, '#b2c2d0');
        box(g, cx - terW * 0.36, base - 24, terW * 0.72, 8, '#aab9c8');
        // 殿身
        box(g, cx - bodyW / 2, base - 50 * sc, bodyW, 27 * sc, '#b1847d');
        box(g, cx - bodyW / 2, base - 50 * sc, bodyW, 1, '#c2968e');
        for (let k = 0; k < Math.round(bodyW / 19); k++) {
          box(g, cx - bodyW / 2 + 4 + k * 19, base - 48 * sc, 1, 23 * sc, 'rgba(126,84,80,0.42)');
        }
        // 下檐
        roofSil(g, cx, base - 64 * sc, Math.round(190 * sc), Math.round(15 * sc), '#93adc3', {
          eave: 4, ridgeK: 0.62, curve: 1.9, eaveCol: '#7f9bb2', ridgeCol: '#a0b6c9',
        });
        tileLines(g, cx, base - 64 * sc, Math.round(190 * sc), Math.round(15 * sc), 'rgba(58,86,112,0.30)', 5);
        // 上层
        box(g, cx - bodyW * 0.35, base - 86 * sc, bodyW * 0.7, 13 * sc, '#b1847d');
        roofSil(g, cx, base - 104 * sc, Math.round(128 * sc), Math.round(17 * sc), '#9cb4c9', {
          eave: 4, ridgeK: 0.40, curve: 1.9, eaveCol: '#7f9bb2',
          ridgeCol: '#a8bccd', ornament: true,
        });
        tileLines(g, cx, base - 104 * sc, Math.round(128 * sc), Math.round(17 * sc), 'rgba(58,86,112,0.28)', 5);
      }
      // 两侧角楼
      for (const cx of [50, 980]) {
        box(g, cx - 22, base - 40, 44, 32, '#b18780');
        roofSil(g, cx, base - 50, 58, 10, '#93adc3', { eave: 3, ridgeK: 0.44, eaveCol: '#7f9bb2' });
        roofSil(g, cx, base - 38, 46, 8, '#9cb4c9', { eave: 2, ridgeK: 0.46 });
      }
    }

    // 空气透视：压向天色（别压太白，否则像雾墙）
    g.globalCompositeOperation = 'source-atop';
    g.fillStyle = 'rgba(198,220,238,0.20)';
    g.fillRect(0, 0, W, H);
    g.globalCompositeOperation = 'source-over';
    return c;
  }

  /* ==========================================================
     中景：宫阙屋檐（屋脊 y≈92，檐口 y≈136，露出墙头之上）
     ========================================================== */
  function buildMid(theme) {
    const W = 1024, H = 360;
    const [c, g] = cv(W, H);
    const wallTop = theme === 'temple' ? 158 : 160;

    function redBody(cx, w, y, h) {
      const hh = Math.max(0, h);
      const bw = w * 0.90;
      // 墙身
      const gr = g.createLinearGradient(0, y, 0, y + hh);
      gr.addColorStop(0, '#8c2e23');
      gr.addColorStop(0.55, '#a03a2c');
      gr.addColorStop(1, '#872a20');
      g.fillStyle = gr;
      g.fillRect(cx - bw / 2, y, bw, hh);
      // 立柱
      for (let k = 0; k < 6; k++) {
        const xx = cx - bw / 2 + 2 + k * (bw - 4) / 5;
        box(g, xx, y, 3, hh, 'rgba(110,28,20,0.55)');
        box(g, xx + 3, y, 1, hh, 'rgba(216,134,106,0.22)');
      }
      // 隔扇门窗（浅木色格心）
      if (hh > 26) {
        const zoneW = bw * 0.62;
        const zx = cx - zoneW / 2;
        const zy = y + 12;
        const zh = hh - 26;
        const wn = Math.max(2, Math.round(zoneW / 20));
        const ww2 = zoneW / wn;
        for (let k = 0; k < wn; k++) {
          const wx = zx + k * ww2;
          box(g, wx, zy, ww2 - 2, zh, '#5e3c22');
          box(g, wx + 1, zy + 2, ww2 - 4, zh - 4, '#d9bd88');
          for (let j = 1; j < 3; j++) box(g, wx + 1 + j * (ww2 - 4) / 3, zy + 2, 1, zh - 4, 'rgba(104,68,30,0.55)');
          for (let j = 1; j < 3; j++) box(g, wx + 1, zy + 2 + j * (zh - 4) / 3, ww2 - 4, 1, 'rgba(104,68,30,0.45)');
        }
        // 檐下阴影
        box(g, zx - 2, zy - 2, zoneW + 4, 2, 'rgba(58,18,12,0.35)');
      }
      // 檐下斗拱
      box(g, cx - bw / 2 - 2, y - 3, bw + 4, 3, '#7d5a28');
      for (let k = 0; k < 10; k++) {
        const xx = cx - bw / 2 + k * bw / 9;
        box(g, xx, y - 3, 4, 3, '#96682a');
        box(g, xx, y - 2, 2, 1, '#c99a3c');
      }
      // 台基（石色，压在墙头）
      box(g, cx - bw / 2 - 4, y + hh, bw + 8, 5, '#b9b09a');
      box(g, cx - bw / 2 - 4, y + hh, bw + 8, 1, '#cdc4ae');
      box(g, cx - bw / 2 - 4, y + hh + 4, bw + 8, 1, 'rgba(58,48,36,0.42)');
    }

    function hall(cx, w, ridge, h) {
      const eave = ridge + h;
      redBody(cx, w, eave, wallTop - eave + 6);
      roofSil(g, cx, ridge, w, h, '#cfa843', {
        eave: 4, ridgeK: 0.40, curve: 1.9,
        eaveCol: '#9d7026', eaveHi: '#e2c06a', ridgeCol: '#e6c273', ridgeHi: '#fbe6ac', ornament: true,
      });
      tileLines(g, cx, ridge, w, h, 'rgba(128,84,20,0.55)', 4);
      tileLines(g, cx, ridge + 1, w, h, 'rgba(255,238,180,0.20)', 4);
      // 屋面明暗
      const rg = g.createLinearGradient(0, ridge, 0, eave);
      rg.addColorStop(0, 'rgba(255,240,190,0.16)');
      rg.addColorStop(0.6, 'rgba(255,240,190,0)');
      rg.addColorStop(1, 'rgba(84,46,10,0.20)');
      g.fillStyle = rg;
      g.fillRect(cx - w / 2 - 4, ridge - 2, w + 8, h + 4);
      // 檐口投影
      box(g, cx - w / 2 - 4, eave - 1, w + 8, 3, 'rgba(56,28,8,0.34)');
      // 斗拱
      for (let k = 0; k < 9; k++) {
        const xx = cx - w * 0.36 + k * (w * 0.72 / 8);
        box(g, xx, eave + 2, 5, 2, '#8a5b2a');
        box(g, xx + 1, eave + 2, 3, 1, '#d9a13c');
      }
      // 匾额
      box(g, cx - 11, eave + 5, 22, 6, '#3b2418');
      box(g, cx - 9, eave + 6, 18, 4, '#6b4426');
      box(g, cx - 2, eave + 7, 4, 2, '#d9a13c');
    }

    // 连续底衬：殿与殿之间不能是空洞，否则升镜头会露出"白墙"
    if (theme === 'temple') {
      box(g, 0, wallTop - 4, W, H - wallTop + 4, '#7f8f78');
      box(g, 0, wallTop - 4, W, 2, '#93a38a');
      for (let y = wallTop + 6; y < H; y += 16) box(g, 0, y, W, 1, 'rgba(58,72,54,0.20)');
    } else {
      // 墙内庭院：升镜头俯瞰时看到的是铺地，而不是一堵红墙
      const cy0 = wallTop + 6;
      const cg = g.createLinearGradient(0, cy0, 0, H);
      cg.addColorStop(0, '#c8c2b2');
      cg.addColorStop(0.55, '#bdb7a7');
      cg.addColorStop(1, '#a9a394');
      g.fillStyle = cg;
      g.fillRect(0, cy0, W, H - cy0);
      // 铺地砖缝
      for (let y = cy0 + 12, row = 0; y < H; y += 13, row++) {
        box(g, 0, y, W, 1, 'rgba(120,112,98,0.22)');
        const off = (row % 2) * 21;
        for (let x = off; x < W; x += 42) box(g, x, y - 12, 1, 13, 'rgba(120,112,98,0.16)');
      }
      // 墙根阴影
      const sg2 = g.createLinearGradient(0, cy0 - 8, 0, cy0 + 22);
      sg2.addColorStop(0, 'rgba(38,20,18,0.34)');
      sg2.addColorStop(1, 'rgba(38,20,18,0)');
      g.fillStyle = sg2;
      g.fillRect(0, cy0 - 8, W, 30);
      // 墙帽（黄琉璃瓦 + 红墙身）
      box(g, 0, wallTop - 8, W, 8, '#9c3227');
      for (let x = 0; x < W; x += 8) {
        box(g, x, wallTop - 10, 7, 3, '#c69a34');
        box(g, x, wallTop - 10, 7, 1, '#eccf86');
      }
      box(g, 0, wallTop - 7, W, 1, 'rgba(70,44,10,0.35)');
      // 庭院里的树影 / 石阶
      for (let i = 0; i < 12; i++) {
        const x = 40 + i * 87 + ((i * 29) % 23);
        ctxEllipse(g, x, cy0 + 30 + (i % 3) * 12, 22, 5, 'rgba(76,84,60,0.16)');
      }
    }

    if (theme === 'temple') {
      // 祈年殿：汉白玉台基 + 三重蓝瓦圆檐
      for (const cx of [250, 820]) {
        // 台基三层
        box(g, cx - 86, 150, 172, 10, '#cbc2ac');
        box(g, cx - 86, 150, 172, 1, '#e6dfcb');
        box(g, cx - 78, 142, 156, 9, '#c0b7a1');
        box(g, cx - 78, 142, 156, 1, '#dcd4bf');
        box(g, cx - 70, 134, 140, 9, '#b4ab95');
        box(g, cx - 70, 134, 140, 1, '#d3cab4');
        // 三层檐（自下而上收分）
        for (let i = 0; i < 3; i++) {
          const t = i / 2;
          const ww = lerp(150, 84, t);
          const yy = 74 + i * 26;
          // 檐下红色楼身（带隔扇窗）
          const bw = ww * 0.52;
          box(g, cx - bw / 2, yy + 12, bw, 16, '#a8483a');
          box(g, cx - bw / 2, yy + 12, bw, 1, '#c25d45');
          for (let k = 0; k < 6; k++) {
            const xx = cx - bw / 2 + 2 + k * (bw - 4) / 5;
            box(g, xx, yy + 14, 1, 12, 'rgba(112,32,26,0.55)');
          }
          box(g, cx - bw * 0.22, yy + 16, bw * 0.44, 8, '#f0d9a8');
          box(g, cx - bw * 0.22, yy + 16, bw * 0.44, 1, '#fff1c8');
          for (let k = 0; k < 4; k++) {
            box(g, cx - bw * 0.22 + k * (bw * 0.44 / 3), yy + 16, 1, 8, 'rgba(120,80,30,0.45)');
          }
          // 蓝瓦圆檐
          roofSil(g, cx, yy, ww, 13, '#587fb0', {
            eave: 4, ridgeK: 0.34, curve: 1.6,
            eaveCol: '#3f6094', eaveHi: '#7ba0cc', ridgeCol: '#6d94c2',
          });
          tileLines(g, cx, yy, ww, 13, 'rgba(26,50,88,0.40)', 4);
          // 檐口阴影
          box(g, cx - ww / 2 - 4, yy + 11, ww + 8, 2, 'rgba(20,34,58,0.32)');
        }
        // 攒尖宝顶
        box(g, cx - 2, 62, 4, 13, '#4d70a0');
        box(g, cx - 4, 58, 8, 4, '#e0b45f');
        box(g, cx - 2, 50, 4, 8, '#d9a13c');
        box(g, cx - 1, 46, 2, 4, '#f2d183');
      }
      // 柏树林
      for (let i = 0; i < 22; i++) {
        cypress(g, 10 + i * 47, 156, 30 + ((i * 7) % 4) * 5, '#6f8d7d', '#7d9b89', '#8aa896');
      }
    } else {
      hall(64, 74, 80, 24);
      hall(212, 52, 92, 15);
      hall(360, 86, 72, 30);
      hall(566, 58, 94, 16);
      hall(706, 70, 82, 22);
      hall(892, 50, 96, 14);
      hall(1006, 66, 86, 20);
      // 角楼
      for (const cx of [470, 810]) {
        roofSil(g, cx, 66, 52, 9, '#b8912f', { eave: 3, ridgeK: 0.42, eaveCol: '#8d6320' });
        box(g, cx - 14, 74, 28, 14, '#9b5a48');
        roofSil(g, cx, 88, 44, 8, '#ab8529', { eave: 3, ridgeK: 0.44, eaveCol: '#8d6320' });
        box(g, cx - 12, 96, 24, 30, '#9b5a48');
        for (let k = 0; k < 2; k++) box(g, cx - 9 + k * 11, 102, 6, 10, '#3a241c');
      }
    }

    g.globalCompositeOperation = 'source-atop';
    g.fillStyle = 'rgba(200,224,236,0.16)';
    g.fillRect(0, 0, W, H);
    g.globalCompositeOperation = 'source-over';
    return c;
  }

/* ==========================================================
     道具
     ========================================================== */
  function lantern(g, x, y, t, withPole) {
    // 挂钩
    box(g, x - 1, y - 4, 2, 4, '#3a2c24');
    // 灯身
    box(g, x - 5, y, 10, 3, '#c0392b');
    box(g, x - 6, y + 3, 12, 8, '#d8483a');
    box(g, x - 5, y + 11, 10, 2, '#c0392b');
    box(g, x - 6, y + 13, 12, 1, '#8e2a20');
    // 光
    box(g, x - 3, y + 5, 6, 4, '#f6c66a');
    box(g, x - 1, y + 5, 2, 4, '#ffe3a0');
    // 竖骨
    for (let i = -1; i <= 1; i++) box(g, x + i * 4, y + 3, 1, 8, 'rgba(120,30,24,0.45)');
    // 穗
    const sway = Math.sin(t * 2 + x * 0.1) * 1.2;
    box(g, x - 1 + sway, y + 14, 2, 4, '#e0b455');
    box(g, x - 1 + sway, y + 18, 2, 2, '#c0392b');
  }

  function bannerFlag(g, x, y, t, h) {
    h = h || 26;
    // 横杆
    box(g, x - 2, y - 2, 12, 2, '#6b4a30');
    box(g, x - 2, y - 2, 12, 1, '#8a6440');
    // 旗面（整体轻微飘动，边缘加波浪）
    const sway = Math.sin(t * 2.2 + x * 0.05) * 1.0;
    const flagW = 9;
    for (let i = 0; i < h; i++) {
      const w2 = flagW + Math.round(Math.sin(i * 0.5 + t * 2) * 0.6);
      box(g, x + sway, y + i, w2, 1, i < 3 ? '#d9a13c' : (i % 6 === 0 ? '#9c2f26' : '#b5432f'));
    }
    // 竖边高光
    box(g, x + sway, y, 1, h, 'rgba(230,150,120,0.35)');
    // 下方燕尾
    box(g, x + sway, y + h, 4, 2, '#b5432f');
    box(g, x + sway + 6, y + h, 3, 2, '#b5432f');
    box(g, x + sway + 1, y + h + 2, 3, 2, '#9c2f26');
    // 金饰
    box(g, x + sway + 3, y + 6, 3, 3, '#f0cd77');
    box(g, x + sway + 4, y + 7, 1, 1, '#b5432f');
  }

  /* 汉白玉望柱 */
  function baluster(g, x, y) {
    box(g, x - 1, y - 8, 3, 8, '#e6e0d0');
    box(g, x - 1, y - 8, 3, 1, '#f6f2e6');
    box(g, x - 2, y - 10, 5, 2, '#efeadb');
  }

  /* ==========================================================
     地面 / 墙 / 台阶（静态层）
     ========================================================== */
  function slabGround(g, x0, x1, top, bottom, theme) {
    const base = theme === 'temple' ? '#a89f8c' : '#a9a08d';
    box(g, x0, top, x1 - x0, bottom - top, base);
    // 石板：大块 + 细缝
    const sw = 44, sh = 16;
    for (let r = 0, y = top + 5; y < bottom; y += sh, r++) {
      for (let x = x0 - (r % 2) * sw / 2; x < x1; x += sw) {
        const seed = (Math.abs(Math.round(x * 3 + y * 7)) % 100) / 100;
        const c = seed > 0.82 ? '#b0a793' : seed > 0.38 ? '#a9a08d' : '#a39a86';
        box(g, Math.max(x0, x + 1), y, Math.min(sw - 3, x1 - x - 1), sh - 2, c);
        box(g, Math.max(x0, x + 1), y, Math.min(sw - 3, x1 - x - 1), 1, 'rgba(255,255,255,0.06)');
      }
    }
    // 顶面压边
    box(g, x0, top, x1 - x0, 3, '#c8bfa9');
    box(g, x0, top, x1 - x0, 1, '#eee6d2');
    box(g, x0, top + 3, x1 - x0, 1, 'rgba(86,74,58,0.42)');
    // 底部渐暗
    const gr = g.createLinearGradient(0, top + 40, 0, bottom);
    gr.addColorStop(0, 'rgba(30,24,20,0)');
    gr.addColorStop(1, 'rgba(30,24,20,0.34)');
    g.fillStyle = gr;
    g.fillRect(x0, top + 40, x1 - x0, Math.max(0, bottom - top - 40));
  }

  /* 汉白玉勾栏（御道两侧） */
  function balustrade(g, x0, x1, y) {
    box(g, x0, y + 6, x1 - x0, 4, '#ddd5c3');
    box(g, x0, y + 6, x1 - x0, 1, '#f2ecdd');
    for (let x = x0 + 8; x < x1 - 4; x += 22) {
      box(g, x - 1, y - 6, 3, 12, '#e9e3d3');
      box(g, x - 1, y - 6, 3, 1, '#f7f3e7');
      box(g, x - 3, y - 8, 7, 2, '#efe9d9');
      box(g, x - 3, y - 8, 7, 1, '#fbf7ec');
    }
  }

  /* 角楼：三层檐，高出墙头 */
  function cornerTower(g, cx, baseY) {
    const bodyW = 46;
    // 台基
    box(g, cx - bodyW / 2 - 4, baseY - 6, bodyW + 8, 8, '#b9ae96');
    box(g, cx - bodyW / 2 - 4, baseY - 6, bodyW + 8, 1, '#d8cfb8');
    // 楼身
    box(g, cx - bodyW / 2, baseY - 44, bodyW, 40, '#b0452f');
    box(g, cx - bodyW / 2, baseY - 44, bodyW, 1, '#c2553c');
    for (let i = 0; i < 4; i++) {
      box(g, cx - bodyW / 2 + 3 + i * 11, baseY - 40, 5, 36, 'rgba(126,38,28,0.40)');
    }
    // 窗
    box(g, cx - 12, baseY - 36, 24, 12, '#3a241c');
    box(g, cx - 11, baseY - 35, 22, 10, '#7a5a34');
    box(g, cx - 10, baseY - 34, 2, 8, '#3a241c');
    box(g, cx - 4, baseY - 34, 2, 8, '#3a241c');
    box(g, cx + 2, baseY - 34, 2, 8, '#3a241c');
    box(g, cx + 8, baseY - 34, 2, 8, '#3a241c');
    // 两层檐
    roofSil(g, cx, baseY - 58, bodyW + 26, 15, '#d3aa46', {
      eave: 4, ridgeK: 0.36, curve: 1.9, eaveCol: '#a2741f', eaveHi: '#e8c878', ridgeCol: '#eacd84', ridgeHi: '#fdeeb6',
    });
    tileLines(g, cx, baseY - 58, bodyW + 26, 15, 'rgba(126,82,18,0.55)', 4);
    box(g, cx - 16, baseY - 43, 32, 8, '#b0452f');
    box(g, cx - 16, baseY - 43, 32, 1, '#c2553c');
    box(g, cx - 9, baseY - 41, 18, 6, '#3a241c');
    box(g, cx - 8, baseY - 40, 16, 4, '#7a5a34');
    roofSil(g, cx, baseY - 72, 40, 14, '#d3aa46', {
      eave: 4, ridgeK: 0.34, curve: 1.9, eaveCol: '#a2741f', eaveHi: '#e8c878', ridgeCol: '#eacd84', ridgeHi: '#fdeeb6', ornament: true,
    });
    tileLines(g, cx, baseY - 72, 40, 14, 'rgba(126,82,18,0.55)', 4);
    // 宝顶
    box(g, cx - 2, baseY - 84, 4, 10, '#c9a24a');
    box(g, cx - 3, baseY - 88, 6, 4, '#e8c878');
    box(g, cx - 1, baseY - 92, 2, 4, '#f2d183');
  }

  /* 门前台阶 */
  function steps(g, cx, w, top, bottom, theme) {
    const n = Math.max(3, Math.round((bottom - top) / 7));
    for (let i = 0; i < n; i++) {
      const y = bottom - (i + 1) * ((bottom - top) / n);
      const ww = w + i * 7;
      box(g, cx - ww / 2, y, ww, (bottom - top) / n, '#cec5b0');
      box(g, cx - ww / 2, y, ww, 1, '#ece5d3');
      box(g, cx - ww / 2, y + (bottom - top) / n - 1, ww, 1, 'rgba(96,84,66,0.30)');
    }
  }

  /* 宫墙（红墙黄瓦） */
  function cityWall(g, x0, x1, top, bottom) {
    const H = bottom - top;

    // 1) 墙身：上暖下暗
    const base = g.createLinearGradient(0, top, 0, bottom);
    base.addColorStop(0, '#bf4c39');
    base.addColorStop(0.30, '#b03c2d');
    base.addColorStop(0.75, '#992f25');
    base.addColorStop(1, '#82261f');
    g.fillStyle = base;
    g.fillRect(x0, top, x1 - x0, H);

    // 2) 壁柱（每 96px）+ 影壁
    const P = 96;
    for (let x = x0 - ((x0 % P) + P) % P; x < x1; x += P) {
      // 影壁（内凹）
      const fw = P - 26;
      const fx = x + 16;
      if (fx + fw < x1) {
        box(g, fx, top + 14, fw, H - 34, 'rgba(150,48,36,0.42)');
        box(g, fx, top + 14, fw, 1, 'rgba(72,22,16,0.45)');
        box(g, fx, top + 14, 1, H - 34, 'rgba(72,22,16,0.38)');
        box(g, fx + fw - 1, top + 14, 1, H - 34, 'rgba(232,150,118,0.16)');
        box(g, fx + 3, top + 17, fw - 6, 1, 'rgba(255,170,130,0.10)');
      }
      // 柱
      const cx = x + 8;
      if (cx < x1) {
        box(g, cx, top, 10, H, 'rgba(128,34,26,0.50)');
        box(g, cx + 10, top, 2, H, 'rgba(236,152,120,0.18)');
        box(g, cx, top, 1, H, 'rgba(64,16,12,0.32)');
      }
    }

    // 3) 墙基：条石三层
    const b = bottom - 15;
    box(g, x0, b, x1 - x0, 15, '#7c7263');
    for (let r = 0; r < 3; r++) {
      const yy = b + r * 5;
      box(g, x0, yy, x1 - x0, 1, 'rgba(44,36,30,0.45)');
      for (let x = x0 - (r % 2) * 13; x < x1; x += 27) {
        box(g, x, yy, 1, 4, 'rgba(44,36,30,0.40)');
        box(g, x + 1, yy + 1, 25, 1, 'rgba(214,200,176,0.14)');
      }
    }
    box(g, x0, b, x1 - x0, 1, 'rgba(232,222,200,0.36)');
    box(g, x0, b - 2, x1 - x0, 2, 'rgba(56,18,14,0.35)');

    // 3.5) 墙头暗线（与远处楼身分开）
    box(g, x0, top - 18, x1 - x0, 2, 'rgba(46,14,10,0.30)');

    // 4) 冰盘檐（砖层）
    box(g, x0, top - 9, x1 - x0, 3, '#9b6f26');
    box(g, x0, top - 9, x1 - x0, 1, '#b98c33');
    for (let x = x0; x < x1; x += 11) box(g, x, top - 9, 1, 3, 'rgba(112,78,22,0.40)');

    // 5) 琉璃瓦顶（两垄，压薄）
    for (let x = x0; x < x1; x += 8) {
      box(g, x, top - 15, 7, 3, '#c9962f');
      box(g, x, top - 15, 7, 1, '#e8c877');
      box(g, x + 6, top - 15, 1, 3, 'rgba(112,74,18,0.45)');
      box(g, x, top - 12, 7, 3, '#b5832a');
      box(g, x, top - 12, 7, 1, '#d8b45f');
      box(g, x + 6, top - 12, 1, 3, 'rgba(96,64,16,0.42)');
    }
    // 瓦当
    for (let x = x0 + 2; x < x1; x += 8) {
      box(g, x, top - 13, 3, 2, '#dfb457');
    }
    box(g, x0, top - 16, x1 - x0, 1, '#8a6220');
    // 檐下阴影
    const ts = g.createLinearGradient(0, top - 2, 0, top + 18);
    ts.addColorStop(0, 'rgba(58,16,12,0.46)');
    ts.addColorStop(1, 'rgba(58,16,12,0)');
    g.fillStyle = ts;
    g.fillRect(x0, top - 2, x1 - x0, 20);
  }

  /* 宫门（拱形门洞 + 门钉 + 匾额） */
  function gate(g, cx, top, bottom, t) {
    const w = 34, h = bottom - top;
    // 门洞（拱）
    box(g, cx - w / 2, top + 6, w, h - 6, '#2a1a18');
    for (let i = 0; i < 6; i++) {
      const ww = w - (6 - i) * 2;
      box(g, cx - ww / 2, top + i, ww, 2, '#2a1a18');
    }
    const ig = g.createLinearGradient(0, top, 0, bottom);
    ig.addColorStop(0, 'rgba(40,24,22,0.95)');
    ig.addColorStop(1, 'rgba(20,12,12,0.55)');
    g.fillStyle = ig;
    g.fillRect(cx - w / 2 + 2, top + 8, w - 4, h - 8);
    // 门框（青石）
    box(g, cx - w / 2 - 3, top + 5, 3, h - 5, '#cfc6b0');
    box(g, cx + w / 2, top + 5, 3, h - 5, '#cfc6b0');
    for (let i = 0; i < 6; i++) {
      const ww = w + 6 - (6 - i) * 2;
      box(g, cx - ww / 2, top + i, ww, 1, '#cfc6b0');
    }
    // 门钉
    box(g, cx - w / 2 + 4, top + 10, w - 8, h - 12, '#7a1f18');
    for (let y = top + 14; y < bottom - 6; y += 7) {
      for (let x = cx - w / 2 + 7; x < cx + w / 2 - 4; x += 7) {
        box(g, x, y, 2, 2, '#d9a13c');
        box(g, x, y, 1, 1, '#f2d183');
      }
    }
    // 中缝
    box(g, cx, top + 10, 1, h - 12, 'rgba(20,10,8,0.7)');
    // 匾额
    box(g, cx - 13, top + 2, 26, 9, '#3b2418');
    box(g, cx - 12, top + 3, 24, 7, '#6b4426');
    box(g, cx - 12, top + 3, 24, 1, '#8a5c33');
    box(g, cx - 5, top + 5, 10, 3, '#d9a13c');
  }

  /* 园墙（天坛，暗红 + 灰瓦） */
  function templeWall(g, x0, x1, top, bottom) {
    const H = bottom - top;
    const base = g.createLinearGradient(0, top, 0, bottom);
    base.addColorStop(0, '#ab6152');
    base.addColorStop(1, '#8c4739');
    g.fillStyle = base;
    g.fillRect(x0, top, x1 - x0, H);

    for (let x = x0 + 22; x < x1 - 50; x += 138) {
      const w = Math.min(92, x1 - x - 18);
      if (w < 36) break;
      box(g, x, top + 10, w, H - 26, 'rgba(126,56,44,0.28)');
      box(g, x, top + 10, w, 1, 'rgba(60,24,18,0.30)');
    }
    for (let x = x0 + 6; x < x1; x += 138) {
      box(g, x, top, 6, H, 'rgba(120,52,42,0.50)');
      box(g, x + 6, top, 2, H, 'rgba(214,150,130,0.18)');
    }
    // 墙基
    box(g, x0, bottom - 10, x1 - x0, 10, '#7b7264');
    for (let x = x0; x < x1; x += 26) box(g, x, bottom - 10, 1, 10, 'rgba(48,40,34,0.40)');
    box(g, x0, bottom - 10, x1 - x0, 1, 'rgba(226,216,196,0.30)');

    // 灰瓦压顶
    for (let x = x0; x < x1; x += 9) {
      box(g, x, top - 10, 8, 5, '#798085');
      box(g, x, top - 10, 8, 1, '#98a0a5');
      box(g, x + 7, top - 10, 1, 5, 'rgba(46,52,56,0.45)');
    }
    box(g, x0, top - 5, x1 - x0, 5, '#5b6166');
    box(g, x0, top - 5, x1 - x0, 1, '#767d82');
    for (let x = x0 + 3; x < x1; x += 9) box(g, x, top - 2, 3, 1, '#9aa2a7');
    box(g, x0, top, x1 - x0, 3, 'rgba(44,22,18,0.40)');
  }

  /* 平台（可站立） */
  function platform(g, p, theme) {
    const x0 = p.x, x1 = p.x + p.w, y = p.y;
    const kind = p.kind || 'stone';
    const W = x1 - x0;

    // 落影（贴着台底，越往下越淡）
    const sg = g.createLinearGradient(0, y + 16, 0, y + 30);
    sg.addColorStop(0, 'rgba(26,18,22,0.26)');
    sg.addColorStop(1, 'rgba(26,18,22,0)');
    g.fillStyle = sg;
    poly(g, [[x0 + 3, y + 16], [x1 - 3, y + 16], [x1 - 7, y + 30], [x0 + 7, y + 30]]);

    if (kind === 'roof') {
      // 黄琉璃檐口
      for (let x = x0; x < x1; x += 7) {
        box(g, x, y, 6, 3, '#e6b34c');
        box(g, x, y, 6, 1, '#f9dd95');
        box(g, x + 5, y, 1, 3, 'rgba(146,96,26,0.45)');
      }
      // 瓦当
      for (let x = x0 + 2; x < x1; x += 7) box(g, x, y + 2, 3, 2, '#f5d68c');
      // 檐下椽
      box(g, x0, y + 3, W, 3, '#a87b2b');
      box(g, x0, y + 3, W, 1, '#c99a3c');
      for (let x = x0 + 4; x < x1 - 2; x += 9) box(g, x, y + 4, 4, 2, '#7d5a1c');
      // 斗拱
      box(g, x0 + 1, y + 6, W - 2, 2, '#8a5b2a');
      for (let x = x0 + 3; x < x1 - 3; x += 13) {
        box(g, x, y + 6, 6, 3, '#b8862f');
        box(g, x + 1, y + 7, 4, 2, '#d9a13c');
      }
      box(g, x0 + 2, y + 9, W - 4, 1, '#6b4718');
      // 收头
      box(g, x0 - 1, y, 2, 4, '#c08e34');
      box(g, x1 - 1, y, 2, 4, '#c08e34');
    } else if (kind === 'wood') {
      // 木栈道
      box(g, x0, y, W, 4, '#9a7549');
      box(g, x0, y, W, 1, '#c39a64');
      for (let x = x0 + 5; x < x1; x += 12) box(g, x, y + 1, 1, 3, 'rgba(88,60,36,0.45)');
      // 横梁
      box(g, x0, y + 4, W, 3, '#7a5836');
      box(g, x0, y + 4, W, 1, '#a37a4c');
      // 斜撑
      for (let x = x0 + 6; x < x1 - 6; x += 22) {
        box(g, x, y + 7, 2, 6, '#6b5134');
        box(g, x - 2, y + 12, 6, 2, '#5c442c');
      }
    } else {
      // 汉白玉须弥座（加厚、加重阴影，避免像薄板）
      // 台面
      box(g, x0, y, W, 3, '#f2ecdd');
      box(g, x0, y, W, 1, '#fdf9ee');
      // 上枋
      box(g, x0, y + 3, W, 5, '#ded6c1');
      for (let x = x0 + 3; x < x1; x += 20) box(g, x, y + 3, 1, 5, 'rgba(146,132,110,0.40)');
      box(g, x0, y + 7, W, 1, 'rgba(120,106,86,0.30)');
      // 束腰（内收，深色）
      poly(g, [[x0, y + 8], [x1, y + 8], [x1 - 4, y + 14], [x0 + 4, y + 14]], '#b3a992');
      for (let x = x0 + 7; x < x1 - 7; x += 15) {
        box(g, x, y + 9, 2, 4, 'rgba(126,112,90,0.45)');
        box(g, x + 2, y + 9, 1, 4, 'rgba(255,252,240,0.30)');
      }
      // 下枋
      poly(g, [[x0 + 4, y + 14], [x1 - 4, y + 14], [x1 - 7, y + 19], [x0 + 7, y + 19]], '#9e9380');
      // 底边重线
      box(g, x0 + 7, y + 19, W - 14, 2, 'rgba(48,38,30,0.55)');
      box(g, x0 + 2, y + 8, W - 4, 1, 'rgba(255,253,244,0.50)');
      // 台身投影
      const sh2 = g.createLinearGradient(0, y + 21, 0, y + 40);
      sh2.addColorStop(0, 'rgba(24,16,20,0.30)');
      sh2.addColorStop(1, 'rgba(24,16,20,0)');
      g.fillStyle = sh2;
      g.fillRect(x0 + 6, y + 21, W - 12, 19);
      // 两端收头
      box(g, x0, y, 2, 12, '#c6bda7');
      box(g, x1 - 2, y, 2, 12, '#c6bda7');
      box(g, x0 + 2, y + 2, 1, 10, 'rgba(255,255,248,0.35)');

      // 望柱栏杆（台后侧）
      const rh = 9;
      // 栏板
      box(g, x0 + 2, y - rh + 3, W - 4, 4, '#e2dbc9');
      box(g, x0 + 2, y - rh + 3, W - 4, 1, '#f5f0e1');
      box(g, x0 + 2, y - rh + 6, W - 4, 1, 'rgba(120,106,84,0.35)');
      // 望柱
      for (let x = x0 + 1; x < x1 - 3; x += 17) {
        box(g, x, y - rh, 3, rh, '#ece6d6');
        box(g, x, y - rh, 3, 1, '#fbf7ec');
        box(g, x + 2, y - rh, 1, rh, 'rgba(140,126,104,0.40)');
        box(g, x - 1, y - rh - 2, 5, 2, '#f2ecdd');
        box(g, x - 1, y - rh - 2, 5, 1, '#fdf9ee');
      }
      // 栏杆在地面的细影
      box(g, x0 + 2, y - 1, W - 4, 1, 'rgba(90,78,62,0.28)');
    }
  }

  /* ==========================================================
     静态关卡层
     ========================================================== */
  function buildStatic(level) {
    const top = level.bgTop ?? -300;
    const bottom = level.bgBottom ?? 300;
    const [c, g] = cv(level.width, bottom - top);
    const Y = (y) => y - top;
    const box2 = (x, y, w, h, col) => box(g, x, Y(y), w, h, col);

    const theme = level.bg;
    const wallTop = theme === 'temple' ? 158 : 160;
    const wallBot = 236;

    // ---- 墙（先画，后面地面/道具盖住底部）----
    const gaps = level.gaps || [];
    const gateSet = new Set((level.gates || []).map((v) => Math.round(v)));
    const segs = [];
    let cursor = 0;
    for (const [a, b] of gaps) { segs.push([cursor, a]); cursor = b; }
    segs.push([cursor, level.width]);

    // ---- 角楼（先画，会被宫墙挡住下半）----
    for (const x of (level.decor.towers || [])) {
      cornerTower(g, x, Y(GROUND_Y) + 2);
    }

    for (const [a, b] of segs) {
      if (b - a <= 0) continue;
      if (theme === 'temple') templeWall(g, a, b, Y(wallTop), Y(wallBot));
      else cityWall(g, a, b, Y(wallTop), Y(wallBot));
    }

    // ---- 地面 / 台（圜丘坛等台体带栏杆）----
    for (const s of level.solids) {
      slabGround(g, s.x, s.x + s.w, Y(s.y), Y(s.y + s.h + 40), theme);
      if (s.y < GROUND_Y - 8) {
        // 台顶汉白玉栏杆（中间留出入口）
        const gy = Y(s.y);
        const gapC = s.x + s.w * 0.5;
        const segs2 = [[s.x + 4, gapC - 34], [gapC + 34, s.x + s.w - 4]];
        for (const [a, b] of segs2) {
          if (b - a < 12) continue;
          box(g, a, gy - 6, b - a, 3, '#e4ddcb');
          box(g, a, gy - 6, b - a, 1, '#f6f1e2');
          box(g, a, gy - 4, b - a, 1, 'rgba(120,106,84,0.32)');
          for (let x = a; x < b - 3; x += 19) {
            box(g, x, gy - 11, 3, 11, '#ece6d6');
            box(g, x, gy - 11, 3, 1, '#fbf7ec');
            box(g, x + 2, gy - 11, 1, 11, 'rgba(140,126,104,0.40)');
            box(g, x - 1, gy - 13, 5, 2, '#f2ecdd');
          }
        }
        // 台阶
        const n = 4;
        for (let i = 0; i < n; i++) {
          const ww = 74 - i * 6;
          const yy = gy + i * 5;
          box(g, gapC - ww / 2, yy, ww, 5, '#d3cab5');
          box(g, gapC - ww / 2, yy, ww, 1, '#efe8d6');
          box(g, gapC - ww / 2, yy + 4, ww, 1, 'rgba(96,82,62,0.30)');
        }
      }
      // 御道：中央浅色石带（弱化）
      const cx0 = s.x + Math.round(s.w * 0.24);
      const cx1 = s.x + Math.round(s.w * 0.76);
      const gy = Y(s.y);
      if (cx1 - cx0 > 40) {
        g.fillStyle = 'rgba(238,230,210,0.20)';
        g.fillRect(cx0, gy + 4, cx1 - cx0, 40);
        box(g, cx0, gy + 4, 1, 40, 'rgba(120,104,82,0.22)');
        box(g, cx1 - 1, gy + 4, 1, 40, 'rgba(120,104,82,0.22)');
        for (let x = cx0 + 24; x < cx1 - 24; x += 62) {
          box(g, x, gy + 6, 1, 36, 'rgba(120,104,82,0.16)');
        }
      }
    }

    // ---- 平台（先给宫墙打投影，再画台体）----
    for (const p of level.platforms) {
      const py = Y(p.y);
      const sh = g.createLinearGradient(0, py + 14, 0, py + 34);
      sh.addColorStop(0, 'rgba(60,16,12,0.34)');
      sh.addColorStop(1, 'rgba(60,16,12,0)');
      g.fillStyle = sh;
      g.fillRect(p.x + 2, py + 14, p.w, 20);
      platform(g, { x: p.x, y: py, w: p.w, kind: p.kind }, theme);
    }

    // ---- 柏树（墙前，可挡墙线）----
    for (const x of (level.decor.trees || [])) {
      const h = 88 + ((Math.round(x) * 13) % 34);
      box(g, x - Math.round(h * 0.16), Y(GROUND_Y) - 2, Math.round(h * 0.32), 3, 'rgba(20,34,26,0.28)');
      cypress(g, x, Y(GROUND_Y) + 2, h, '#2b4636', '#395845', '#466a52');
    }

    // ---- 宫墙上的灯笼 ----
    for (const x of (level.decor.lanterns || [])) {
      box(g, x - 7, Y(wallTop) - 3, 14, 2, '#4a3122');
      box(g, x - 1, Y(wallTop) - 1, 2, 5, '#3a2c24');
      lantern(g, x, Y(wallTop) + 3, 0);
    }

    // ---- 幡旗 ----
    const bannerXs = level.bg === 'city'
      ? [250, 780, 1180, 1520, 2040, 2380, 2760, 3080, 3460]
      : [200, 700, 1150, 1700, 2100, 2420];
    for (const x of bannerXs) {
      if (x < level.width - 60) bannerFlag(g, x, Y(wallTop) + 8, 0, 24);
    }

    // ---- 宫门 ----
    for (const gx of (level.gates || [])) {
      gate(g, gx, Y(wallTop - 8), Y(GROUND_Y - 2), 0);
      // 门前石阶
      steps(g, gx, 44, Y(GROUND_Y - 6), Y(GROUND_Y + 2), theme);
    }

    // ---- 石狮 / 香炉 ----
    for (const x of (level.decor.lions || [])) {
      const y = Y(GROUND_Y) + 2;
      const b = '#c9c2b0';
      box(g, x - 9, y - 4, 19, 4, '#b3ab98');
      box(g, x - 7, y - 16, 14, 12, b);
      box(g, x - 7, y - 16, 14, 2, '#ddd6c4');
      box(g, x - 4, y - 22, 9, 7, '#d6cfbc');
      box(g, x - 3, y - 21, 3, 3, '#8f8878');
      box(g, x + 1, y - 21, 3, 3, '#8f8878');
      box(g, x - 5, y - 24, 3, 2, '#b3ab98');
      box(g, x + 4, y - 24, 3, 2, '#b3ab98');
      box(g, x - 8, y - 12, 2, 8, 'rgba(90,84,70,0.30)');
    }

    // ---- 石灯（夹在御道两侧）----
    for (const x of (level.decor.stoneLamps || [])) {
      const y = Y(GROUND_Y) + 2;
      box(g, x - 7, y - 5, 15, 5, '#a9a290');
      box(g, x - 7, y - 5, 15, 1, '#c2bba7');
      box(g, x - 3, y - 18, 7, 13, '#b4ad9a');
      box(g, x - 3, y - 18, 2, 13, '#c9c2ae');
      box(g, x - 7, y - 24, 15, 6, '#c0b9a5');
      box(g, x - 7, y - 24, 15, 1, '#d8d1bd');
      box(g, x - 4, y - 22, 9, 3, 'rgba(58,48,36,0.55)');
      box(g, x - 9, y - 27, 19, 3, '#b4ad9a');
      box(g, x - 9, y - 27, 19, 1, '#cdc6b2');
      box(g, x - 2, y - 31, 5, 4, '#c0b9a5');
      box(g, x - 9, y - 4, 19, 2, 'rgba(40,32,24,0.18)');
    }

    // ---- 铜香炉（带香烟）----
    for (const x of (level.decor.censers || [])) {
      const y = Y(GROUND_Y) + 2;
      box(g, x - 11, y - 5, 23, 5, '#6d6455');
      box(g, x - 11, y - 5, 23, 1, '#877d6b');
      // 三足
      box(g, x - 7, y - 9, 3, 5, '#4a4136');
      box(g, x + 4, y - 9, 3, 5, '#4a4136');
      // 炉身
      box(g, x - 9, y - 17, 19, 9, '#7a6a3c');
      box(g, x - 9, y - 17, 19, 1, '#a2913f');
      box(g, x - 9, y - 17, 3, 9, '#8f7c46');
      // 双耳
      box(g, x - 12, y - 19, 3, 4, '#8a7434');
      box(g, x + 10, y - 19, 3, 4, '#8a7434');
      // 炉口
      box(g, x - 10, y - 20, 21, 4, '#b39a4a');
      box(g, x - 10, y - 20, 21, 1, '#d8bd63');
      box(g, x - 6, y - 19, 13, 2, '#4a3a18');
      // 香烟
      for (let i = 0; i < 10; i++) {
        const yy = y - 22 - i * 3;
        const dx = Math.round(Math.sin(i * 0.7 + x) * (i * 0.35));
        box(g, x + dx, yy, i > 6 ? 1 : 2, 2, `rgba(226,226,220,${0.30 - i * 0.024})`);
      }
    }

    return c;
  }

  return {
    mix, box, roofSil, tileLines, cypress, pagoda, cloudShape,
    drawSky, drawClouds, drawBirds,
    buildFar, buildMountains, buildCity, buildMid,
    lantern, bannerFlag, baluster, balustrade, buildStatic, platform, cornerTower,
  };
})();
