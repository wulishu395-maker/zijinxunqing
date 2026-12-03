/* ---------------- 关卡数据（与 Unity 的 LevelData.cs 对应） ---------------- */
// 关卡数据：坐标单位为像素，地面顶部 y=208
// hazards 说明：
//   spike   地刺（铜钉）      x, w, y（默认地面）
//   flame   铜火盆喷火        x, period, delay, col（火柱高）
//   fall    檐口坠瓦          x, y（起始高度）, w
//   crumble 会塌的琉璃瓦平台  x, y（平台面）, w
//   mover   移动平台          x, y, w, axis:'x'|'y', range, speed, phase
const GROUND_Y = 208;

const LEVELS = [
  {
    id: 1,
    name: '第一章 · 紫禁城',
    objective: '沿御道向北，避机关登宫檐，集齐三枚凤钗碎片',
    width: 4700,
    bgTop: -300, bgBottom: 300, camMinY: -190,
    spawn: { x: 70, y: GROUND_Y },
    bg: 'city',
    solids: [
      { x: 0, y: GROUND_Y, w: 880, h: 70 },
      { x: 950, y: GROUND_Y, w: 760, h: 70 },
      { x: 1790, y: GROUND_Y, w: 830, h: 70 },
      { x: 2700, y: GROUND_Y, w: 940, h: 70 },
      { x: 3710, y: GROUND_Y, w: 990, h: 70 },
    ],
    gaps: [[880, 950], [1710, 1790], [2620, 2700], [3640, 3710]],
    platforms: [
      // ① 开场：跨水 + 三级月台
      { x: 260, y: 176, w: 86, kind: 'stone' },
      { x: 380, y: 140, w: 64, kind: 'roof' },
      { x: 490, y: 108, w: 66, kind: 'stone' },
      { x: 566, y: 172, w: 70, kind: 'stone' },

      // ② 第一段登檐：四层（顶部藏碎片）
      { x: 1000, y: 176, w: 78, kind: 'stone' },
      { x: 1100, y: 144, w: 66, kind: 'stone' },
      { x: 1200, y: 112, w: 62, kind: 'roof' },
      { x: 1290, y: 80, w: 70, kind: 'roof' },
      { x: 1380, y: 112, w: 64, kind: 'stone' },
      { x: 1470, y: 144, w: 70, kind: 'roof' },
      { x: 1560, y: 176, w: 74, kind: 'stone' },
      { x: 1640, y: 140, w: 60, kind: 'stone' },

      // ③ 中段塔楼：五层，最高处留一枚碎片
      { x: 1850, y: 176, w: 74, kind: 'stone' },
      { x: 1950, y: 144, w: 62, kind: 'stone' },
      { x: 2040, y: 112, w: 60, kind: 'roof' },
      { x: 2120, y: 80, w: 66, kind: 'roof' },
      { x: 2200, y: 112, w: 60, kind: 'stone' },
      { x: 2280, y: 144, w: 66, kind: 'stone' },
      { x: 2360, y: 176, w: 70, kind: 'stone' },

      // ④ 下坡：檐角层层跌落
      { x: 2700, y: 176, w: 80, kind: 'stone' },
      { x: 2790, y: 144, w: 66, kind: 'roof' },
      { x: 2880, y: 112, w: 62, kind: 'stone' },
      { x: 2970, y: 80, w: 66, kind: 'roof' },
      { x: 3060, y: 112, w: 62, kind: 'stone' },
      { x: 3150, y: 144, w: 66, kind: 'stone' },
      { x: 3240, y: 176, w: 72, kind: 'stone' },

      // ⑤ 终段：浮台、塌瓦、坠瓦齐上
      { x: 3480, y: 120, w: 60, kind: 'roof' },
      { x: 3570, y: 90, w: 56, kind: 'roof' },
      { x: 3680, y: 150, w: 64, kind: 'stone' },
      { x: 3770, y: 120, w: 58, kind: 'roof' },
      { x: 3860, y: 90, w: 62, kind: 'roof' },
      { x: 4070, y: 90, w: 60, kind: 'roof' },
      { x: 4160, y: 120, w: 64, kind: 'stone' },
      { x: 4260, y: 150, w: 70, kind: 'stone' },
    ],
    hazards: [
      // 地刺
      { type: 'spike', x: 336, w: 44 },
      { type: 'spike', x: 1594, w: 40 },
      { type: 'spike', x: 2820, w: 44 },
      { type: 'spike', x: 3300, w: 52 },
      { type: 'spike', x: 4300, w: 56 },
      // 铜火盆
      { type: 'flame', x: 722, period: 2.6, delay: 0.15, col: 52 },
      { type: 'flame', x: 1188, period: 2.2, delay: 0.9, col: 56 },
      { type: 'flame', x: 2452, period: 2.8, delay: 0.4, col: 52 },
      { type: 'flame', x: 3132, period: 2.4, delay: 1.2, col: 58 },
      { type: 'flame', x: 4120, period: 2.2, delay: 0.5, col: 56 },
      // 檐口坠瓦
      { type: 'fall', x: 1930, y: -40, w: 24 },
      { type: 'fall', x: 2230, y: -30, w: 24 },
      { type: 'fall', x: 3820, y: -60, w: 22 },
      { type: 'fall', x: 4180, y: -50, w: 22 },
      // 会塌的琉璃瓦
      { type: 'crumble', x: 1362, y: 96, w: 50 },
      { type: 'crumble', x: 2470, y: 120, w: 52 },
      { type: 'crumble', x: 3902, y: 112, w: 54 },
      // 移动的铜云台
      { type: 'mover', x: 2060, y: 44, w: 54, axis: 'x', range: 64, speed: 1.0, phase: 0 },
      { type: 'mover', x: 3440, y: 126, w: 56, axis: 'y', range: 52, speed: 1.1, phase: 1.5 },
      { type: 'mover', x: 3960, y: 96, w: 58, axis: 'y', range: 54, speed: 1.0, phase: 0.6 },
      { type: 'mover', x: 4330, y: 60, w: 60, axis: 'x', range: 80, speed: 0.9, phase: 2.2 },
    ],
    shards: [{ x: 1298, y: 56 }, { x: 2130, y: 56 }, { x: 3872, y: 66 }],
    hearts: [{ x: 1012, y: 148 }, { x: 2372, y: 148 }, { x: 3168, y: 116 }, { x: 4272, y: 122 }],
    enemies: [
      { x: 760, a: 640, b: 862 },
      { x: 1500, a: 1170, b: 1690 },
      { x: 1900, a: 1810, b: 2600 },
      { x: 2740, a: 2705, b: 2960 },
      { x: 2960, a: 2705, b: 3230 },
      { x: 3350, a: 3270, b: 3630 },
      { x: 3900, a: 3720, b: 4100 },
      { x: 4420, a: 4280, b: 4620 },
    ],
    checkpoint: { x: 2726, y: GROUND_Y },
    gate: { x: 4560, y: GROUND_Y },
    gates: [640, 1700, 2626, 3400],
    decor: {
      trees: [180, 560, 800, 1060, 1440, 1760, 2080, 2380, 2660, 3040, 3400, 3600, 4360],
      lanterns: [320, 900, 1460, 2140, 2900, 3420, 4200],
      lions: [3560, 4440],
      towers: [1180, 3350],
      censers: [420, 2250, 4090],
      stoneLamps: [760, 1520, 2920, 3720],
    },
  },
  {
    id: 2,
    name: '第二章 · 天坛',
    objective: '穿过长廊机关，登上圜丘坛三层，击退统领救出晶晶姐',
    width: 3900,
    bgTop: -300, bgBottom: 300, camMinY: -190,
    spawn: { x: 70, y: GROUND_Y },
    bg: 'temple',
    solids: [
      { x: 0, y: GROUND_Y, w: 760, h: 70 },
      { x: 830, y: GROUND_Y, w: 760, h: 70 },
      { x: 1660, y: GROUND_Y, w: 900, h: 70 },
      { x: 2630, y: GROUND_Y, w: 1270, h: 70 },
      // 圜丘坛三层台
      { x: 2700, y: 176, w: 720, h: 40 },
      { x: 2760, y: 144, w: 600, h: 34 },
      { x: 2820, y: 112, w: 480, h: 34 },
      { x: 2880, y: 80, w: 360, h: 34 },
    ],
    gaps: [[760, 830], [1590, 1660]],
    platforms: [
      { x: 300, y: 168, w: 80, kind: 'stone' },
      { x: 880, y: 168, w: 70, kind: 'stone' },
      { x: 980, y: 136, w: 56, kind: 'stone' },
      { x: 1080, y: 104, w: 58, kind: 'stone' },
      { x: 1180, y: 136, w: 60, kind: 'stone' },
      { x: 1280, y: 168, w: 74, kind: 'stone' },
      { x: 1750, y: 160, w: 84, kind: 'stone' },
      { x: 1860, y: 128, w: 64, kind: 'stone' },
      { x: 1960, y: 96, w: 60, kind: 'stone' },
      { x: 2060, y: 128, w: 62, kind: 'stone' },
      { x: 2200, y: 158, w: 74, kind: 'stone' },
      { x: 2320, y: 128, w: 60, kind: 'stone' },
      { x: 2440, y: 160, w: 70, kind: 'stone' },
    ],
    hazards: [
      { type: 'spike', x: 512, w: 48 },
      { type: 'spike', x: 2528, w: 44 },
      { type: 'spike', x: 3050, w: 52 },
      { type: 'flame', x: 1726, period: 2.4, delay: 0.3, col: 54 },
      { type: 'flame', x: 2560, period: 2.2, delay: 1.0, col: 52 },
      { type: 'fall', x: 1840, y: -40, w: 22 },
      { type: 'fall', x: 2340, y: -30, w: 22 },
      { type: 'crumble', x: 1452, y: 100, w: 52 },
      { type: 'crumble', x: 2112, y: 96, w: 50 },
      { type: 'mover', x: 1330, y: 104, w: 58, axis: 'x', range: 70, speed: 1.0, phase: 0.4 },
      { type: 'mover', x: 2500, y: 122, w: 56, axis: 'y', range: 42, speed: 0.9, phase: 1.2 },
    ],
    shards: [],
    hearts: [{ x: 820, y: 184 }, { x: 1560, y: 184 }, { x: 2400, y: 130 }, { x: 2900, y: 56 }],
    enemies: [
      { x: 1300, a: 900, b: 1560 },
      { x: 2100, a: 1700, b: 2520 },
      { x: 2760, y: 176, a: 2700, b: 3400 },
    ],
    boss: { x: 3100, y: 80, a: 2920, b: 3220 },
    checkpoint: { x: 2500, y: GROUND_Y },
    princess: { x: 3178, y: 80 },
    gates: [500, 1300, 2200],
    decor: {
      trees: [120, 420, 660, 900, 1240, 1600, 2000, 2380, 2560],
      lanterns: [300, 800, 1500, 2100, 2500],
      lions: [],
      towers: [1780],
      censers: [560, 1900, 2600],
      stoneLamps: [700, 1550, 2300],
    },
  },
];



/* ==========================================================
   紫禁寻卿 · 像素横版（Canvas 2D，无第三方依赖）
   ========================================================== */

const CW = 480, CH = 270;
const MAX_HP = 5;

const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d');
ctx.imageSmoothingEnabled = false;

/* ---------------- 资源 ---------------- */
const FILES = {
  groundTop: 'assets/tile_ground_top.png',
  groundFill: 'assets/tile_ground_fill.png',
  stone: 'assets/tile_stone.png',
  wall: 'assets/tile_wall.png',
  roof: 'assets/tile_roof.png',
  water0: 'assets/tile_water_0.png',
  water1: 'assets/tile_water_1.png',
  water2: 'assets/tile_water_2.png',
  lantern: 'assets/prop_lantern.png',
  tree: 'assets/prop_tree.png',
  lion: 'assets/prop_lion.png',
  gate: 'assets/prop_gate.png',
  shard: 'assets/prop_shard_0.png',
  shard2: 'assets/prop_shard_1.png',
  cloud: 'assets/prop_cloud.png',
  banner: 'assets/prop_banner.png',
  lattice: 'assets/tile_lattice.png',
  heart: 'assets/ui_heart.png',
  hero: 'assets/hero.png',
  guard: 'assets/guard.png',
  boss: 'assets/boss.png',
  princess: 'assets/princess_sprite.png',
  hallBig: 'assets/bld_hall_big.png',
  hallSmall: 'assets/bld_hall_small.png',
  pavilion: 'assets/bld_pavilion.png',
  wallSeg: 'assets/bld_wall.png',
};

const IMG = {};
function loadAll() {
  return Promise.all(Object.entries(FILES).map(([k, src]) => new Promise((res) => {
    const im = new Image();
    im.onload = () => { IMG[k] = im; res(); };
    im.onerror = () => { console.warn('missing', src); res(); };
    im.src = src;
  })));
}

function tinted(img, color, alpha) {
  const c = document.createElement('canvas');
  c.width = img.width; c.height = img.height;
  const g = c.getContext('2d');
  g.imageSmoothingEnabled = false;
  g.drawImage(img, 0, 0);
  g.globalCompositeOperation = 'source-atop';
  g.globalAlpha = alpha;
  g.fillStyle = color;
  g.fillRect(0, 0, c.width, c.height);
  return c;
}

/* ---------------- 音效 ---------------- */
const SFX = {
  ac: null, master: null, muted: false, musicTimer: null, step: 0,
  init() {
    if (this.ac) return;
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    this.ac = new AC();
    this.master = this.ac.createGain();
    this.master.gain.value = 0.5;
    this.master.connect(this.ac.destination);
    this.startMusic();
  },
  tone(freq, dur, type = 'square', gain = 0.12, slide = 0) {
    if (!this.ac || this.muted) return;
    const t = this.ac.currentTime;
    const o = this.ac.createOscillator();
    const g = this.ac.createGain();
    o.type = type;
    o.frequency.setValueAtTime(freq, t);
    if (slide) o.frequency.exponentialRampToValueAtTime(Math.max(40, freq + slide), t + dur);
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(gain, t + 0.012);
    g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    o.connect(g); g.connect(this.master);
    o.start(t); o.stop(t + dur + 0.02);
  },
  noise(dur = 0.12, gain = 0.15, hp = 800) {
    if (!this.ac || this.muted) return;
    const t = this.ac.currentTime;
    const len = Math.floor(this.ac.sampleRate * dur);
    const buf = this.ac.createBuffer(1, len, this.ac.sampleRate);
    const data = buf.getChannelData(0);
    for (let i = 0; i < len; i++) data[i] = (Math.random() * 2 - 1) * (1 - i / len);
    const src = this.ac.createBufferSource(); src.buffer = buf;
    const f = this.ac.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = hp;
    const g = this.ac.createGain(); g.gain.value = gain;
    src.connect(f); f.connect(g); g.connect(this.master);
    src.start(t);
  },
  jump() { this.tone(420, 0.12, 'square', 0.07, 260); },
  slash() { this.noise(0.1, 0.1, 1600); this.tone(680, 0.07, 'triangle', 0.05, -300); },
  hit() { this.noise(0.09, 0.16, 300); this.tone(150, 0.09, 'square', 0.08, -60); },
  hurt() { this.tone(190, 0.22, 'sawtooth', 0.09, -120); },
  pickup() { this.tone(880, 0.09, 'triangle', 0.1); setTimeout(() => this.tone(1320, 0.12, 'triangle', 0.08), 80); },
  gate() { this.tone(180, 0.5, 'sine', 0.12, 40); this.tone(90, 0.7, 'sine', 0.1, -20); },
  win() {
    const seq = [523, 659, 784, 1046, 784, 1046];
    seq.forEach((f, i) => setTimeout(() => this.tone(f, 0.35, 'triangle', 0.1), i * 150));
  },
  startMusic() {
    const scale = [220, 246.9, 293.7, 329.6, 392, 440, 493.9, 587.3];
    const pattern = [0, 2, 4, 3, 5, 4, 2, 1, 0, 3, 4, 6, 5, 4, 1, 2];
    this.musicTimer = setInterval(() => {
      if (this.muted || !this.ac) return;
      const f = scale[pattern[this.step % pattern.length]];
      this.step++;
      this.tone(f, 0.55, 'triangle', 0.035);
      if (this.step % 8 === 0) this.tone(f / 2, 1.6, 'sine', 0.03);
    }, 480);
  },
  toggle() { this.muted = !this.muted; },
};

/* ---------------- 输入 ---------------- */
const keys = Object.create(null);
const touch = { left: false, right: false, jump: false, attack: false };
const isLeft = () => keys['KeyA'] || keys['ArrowLeft'] || touch.left;
const isRight = () => keys['KeyD'] || keys['ArrowRight'] || touch.right;
const isJump = () => keys['Space'] || keys['KeyW'] || keys['ArrowUp'] || touch.jump;
const isAttack = () => keys['KeyJ'] || keys['KeyK'] || touch.attack;

window.addEventListener('keydown', (e) => {
  if (['Space', 'ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown'].includes(e.code)) e.preventDefault();
  if (!keys[e.code] && (e.code === 'Space' || e.code === 'KeyJ')) {
    if (e.code === 'Space') jumpBuffer = 0.14;
    if (e.code === 'KeyJ') attackBuffer = 0.16;
  }
  keys[e.code] = true;
  if (e.code === 'KeyM') { SFX.toggle(); toast(SFX.muted ? '已静音' : '声音开启'); }
});
window.addEventListener('keyup', (e) => { keys[e.code] = false; });

let jumpBuffer = 0, attackBuffer = 0;

/* ---------------- 工具 ---------------- */
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const lerp = (a, b, t) => a + (b - a) * t;
function overlap(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}

/* ---------------- 游戏状态 ---------------- */
const game = {
  state: 'title', // title | play | transition | dead | ending
  levelIndex: 0,
  level: null,
  staticCanvas: null,
  farLayer: null,
  midLayer: null,
  cam: 0,
  camY: 0,
  layers: null,
  time: 0,
  shake: 0,
  fade: 0,
  hp: MAX_HP,
  shards: 0,
  shardTotal: 3,
  checkpoint: { x: 70, y: GROUND_Y },
  enemies: [],
  shardsList: [],
  heartsList: [],
  particles: [],
  bossDead: false,
  played: false,
  deathTimer: 0,
  endTimer: 0,
};

const player = {
  x: 70, y: GROUND_Y, vx: 0, vy: 0,
  w: 16, h: 28,
  facing: 1,
  onGround: false,
  groundPlat: null,
  coyote: 0,
  anim: 'idle',
  animT: 0,
  attackT: 0,
  attackDone: false,
  invuln: 0,
  hitFlash: 0,
  dustT: 0,
};

/* ---------------- 关卡构建 ---------------- */
function rectOf(p) { return { x: p.x - p.w / 2, y: p.y - p.h, w: p.w, h: p.h }; }

function allSolids() {
  const out = [];
  for (const s of game.level.solids) out.push({ x: s.x, y: s.y, w: s.w, h: s.h, oneWay: false });
  for (const p of game.plats) {
    if (p.trap && p.trap.state === 'gone') continue;
    out.push(p);
  }
  return out;
}

/* ---------------- 机关 ---------------- */
function makeTrap(h) {
  const base = { type: h.type, x: h.x, y: h.y === undefined ? GROUND_Y : h.y, w: h.w || 40 };
  if (h.type === 'spike') return Object.assign(base, { h: 9 });
  if (h.type === 'flame') return Object.assign(base, {
    period: h.period || 2.4, delay: h.delay || 0, col: h.col || 52,
    t: h.phase || 0, on: false, k: 0,
  });
  if (h.type === 'fall') return Object.assign(base, {
    y0: h.y, w: h.w || 22, h: 15, vy: 0, state: 'wait', timer: 0, rot: 0,
  });
  if (h.type === 'crumble') return Object.assign(base, {
    state: 'solid', timer: 0, respawn: 0, plat: null,
  });
  if (h.type === 'mover') return Object.assign(base, {
    x0: h.x, y0: h.y, axis: h.axis || 'x', range: h.range || 60,
    speed: h.speed || 0.8, t: h.phase || 0, dx: 0, dy: 0, plat: null,
  });
  return base;
}

let bgCache = {};
function getBgLayers(theme) {
  if (!bgCache[theme]) {
    bgCache[theme] = {
      far: BG.buildFar(theme),
      mountains: BG.buildMountains(theme),
      city: BG.buildCity(theme),
      mid: BG.buildMid(theme),
    };
  }
  return bgCache[theme];
}

function drawParallax(layer, cam, camY, f, fy) {
  const w = layer.width;
  const off = -(((cam * f) % w) + w) % w;
  const y = Math.round(-camY * (fy === undefined ? f : fy));
  ctx.globalAlpha = 1;
  for (let x = off; x < CW; x += w) {
    ctx.drawImage(layer, Math.round(x), y);
  }
}

function loadLevel(index) {
  const level = LEVELS[index];
  game.level = level;
  game.levelIndex = index;
  game.staticCanvas = BG.buildStatic(level);
  game.layers = getBgLayers(level.bg);
  game.shards = 0;
  game.shardTotal = level.shards.length;
  game.hp = MAX_HP;
  game.bossDead = false;
  game.enemies = [];
  for (const e of level.enemies) {
    game.enemies.push(makeGuard(e.x, e.a, e.b, e.y));
  }
  if (level.boss) game.enemies.push(makeBoss(level.boss.x, level.boss.a, level.boss.b, level.boss.y));
  // 运行时平台（含塌瓦与浮台）
  game.plats = level.platforms.map((p) => ({
    x: p.x, y: p.y, w: p.w, h: 12, oneWay: true, kind: p.kind || 'stone', trap: null,
  }));
  game.traps = (level.hazards || []).map(makeTrap);
  for (const t of game.traps) {
    if (t.type === 'crumble' || t.type === 'mover') {
      const plat = { x: t.x, y: t.y, w: t.w, h: 12, oneWay: true, kind: 'stone', trap: t };
      t.plat = plat;
      game.plats.push(plat);
    }
  }
  game.shardsList = level.shards.map((s, i) => ({ x: s.x, y: s.y, got: false, phase: i * 1.7 }));
  game.heartsList = (level.hearts || []).map((h) => ({ x: h.x, y: h.y, got: false }));
  game.checkpoint = { x: level.spawn.x, y: level.spawn.y };
  player.x = level.spawn.x; player.y = level.spawn.y;
  player.vx = 0; player.vy = 0; player.facing = 1;
  player.invuln = 0; player.attackT = 0; player.anim = 'idle';
  game.cam = clamp(player.x - CW * 0.4, 0, level.width - CW);
  game.camY = 0;
  game.particles = [];
  updateHUD();
}

function makeGuard(x, a, b, y) {
  return {
    type: 'guard', x, y: y || GROUND_Y, w: 18, h: 30,
    a, b, dir: 1, speed: 0.55,
    hp: 2, maxHp: 2, dead: false, flash: 0, animT: Math.random() * 2,
    atkCd: 0, hurtT: 0,
  };
}

function makeBoss(x, a, b, y) {
  return {
    type: 'boss', x, y: y || GROUND_Y, w: 30, h: 44,
    a, b, dir: -1, speed: 0.5,
    hp: 10, maxHp: 10, dead: false, flash: 0, animT: 0,
    atkCd: 0, hurtT: 0, dmg: 2,
  };
}

/* ---------------- 物理 ---------------- */
function updatePlayer(dt) {
  const p = player;
  const accel = 0.42, maxV = 2.75, fric = 0.72;

  let dir = 0;
  if (isLeft()) dir -= 1;
  if (isRight()) dir += 1;

  if (p.attackT > 0) {
    dir *= 0.35;
  }

  if (dir !== 0) {
    p.vx += dir * accel;
    p.facing = dir > 0 ? 1 : -1;
  } else {
    p.vx *= fric;
    if (Math.abs(p.vx) < 0.05) p.vx = 0;
  }
  p.vx = clamp(p.vx, -maxV, maxV);

  // 跳跃（含土狼时间）
  if (jumpBuffer > 0) jumpBuffer -= dt;
  if (p.coyote > 0) p.coyote -= dt;
  if (jumpBuffer > 0 && p.coyote > 0 && p.attackT <= 0) {
    p.vy = -8.7;
    p.onGround = false;
    p.coyote = 0;
    jumpBuffer = 0;
    SFX.jump();
    spawnDust(p.x, p.y, 4);
  }
  if (!isJump() && p.vy < -3.2) p.vy = -3.2;

  p.vy = Math.min(p.vy + 0.56, 11);

  // 攻击
  if (attackBuffer > 0) attackBuffer -= dt;
  if (attackBuffer > 0 && p.attackT <= 0) {
    p.attackT = 0.34;
    p.attackDone = false;
    game.attackId++;
    attackBuffer = 0;
    SFX.slash();
  }
  if (p.attackT > 0) {
    p.attackT -= dt;
    const t = 0.34 - p.attackT;
    if (t > 0.06 && t < 0.2) {
      const hb = {
        x: p.facing > 0 ? p.x + 2 : p.x - 30,
        y: p.y - 30, w: 28, h: 26,
      };
      for (const e of game.enemies) {
        if (e.dead) continue;
        const eb = { x: e.x - e.w / 2, y: e.y - e.h, w: e.w, h: e.h };
        if (overlap(hb, eb)) {
          e.hitBy = e.hitBy || new Set();
          if (!e.hitBy.has(game.attackId)) {
            e.hitBy.add(game.attackId);
            damageEnemy(e, 1);
          }
        }
      }
    }
    if (p.attackT <= 0) p.attackT = 0;
  }

  // 水平移动 + 碰撞
  const solids = allSolids();
  p.x += p.vx;
  for (const s of solids) {
    if (s.oneWay) continue;
    const r = rectOf(p);
    if (overlap(r, s)) {
      if (p.vx > 0) p.x = s.x - p.w / 2;
      else if (p.vx < 0) p.x = s.x + s.w + p.w / 2;
      p.vx = 0;
    }
  }

  // 垂直移动 + 碰撞
  p.onGround = false;
  p.groundPlat = null;
  const prevY = p.y;
  p.y += p.vy;
  for (const s of solids) {
    const r = rectOf(p);
    if (s.oneWay) {
      if (p.vy > 0 && prevY <= s.y + 2 && overlap(r, s)) {
        p.y = s.y;
        p.vy = 0;
        p.onGround = true;
        p.groundPlat = s;
      }
      continue;
    }
    if (overlap(r, s)) {
      if (p.vy > 0) {
        p.y = s.y;
        p.vy = 0;
        p.onGround = true;
      } else if (p.vy < 0) {
        p.y = s.y + s.h + p.h;
        p.vy = 0;
      }
    }
  }
  if (p.onGround) p.coyote = 0.1;

  // 掉入水中
  if (p.y > game.level.bgBottom - 30) {
    hurtPlayer(1, 0, true);
    p.x = game.checkpoint.x;
    p.y = game.checkpoint.y - 30;
    p.vx = 0; p.vy = 0;
  }

  // 边界
  p.x = clamp(p.x, 12, game.level.width - 12);

  // 动画状态
  if (p.attackT > 0) p.anim = 'attack';
  else if (!p.onGround) p.anim = p.vy < 0 ? 'jump' : 'fall';
  else if (Math.abs(p.vx) > 0.4) p.anim = 'run';
  else p.anim = 'idle';
  p.animT += dt * (p.anim === 'run' ? Math.abs(p.vx) * 5 : 6);

  if (p.invuln > 0) p.invuln -= dt;
  if (p.hitFlash > 0) p.hitFlash -= dt;

  // 跑动扬尘
  if (p.onGround && Math.abs(p.vx) > 1.6) {
    p.dustT -= dt;
    if (p.dustT <= 0) { p.dustT = 0.12; spawnDust(p.x - p.facing * 5, p.y, 1); }
  }
}

game.attackId = 0;

function damageEnemy(e, dmg) {
  e.hp -= dmg;
  e.flash = 0.14;
  e.hurtT = 0.22;
  e.hurtDir = player.facing;
  game.shake = Math.max(game.shake, 2.2);
  SFX.hit();
  for (let i = 0; i < 5; i++) {
    game.particles.push({
      x: e.x + (Math.random() - 0.5) * 10, y: e.y - e.h * 0.6,
      vx: (Math.random() - 0.5) * 1.6 + player.facing * 0.6,
      vy: -Math.random() * 1.4, life: 0.35, max: 0.35,
      color: i % 2 ? '#ffe9a8' : '#d9a13c', size: 2,
    });
  }
  if (e.hp <= 0 && !e.dead) {
    e.dead = true;
    e.deadT = 0.5;
    SFX.tone(120, 0.3, 'sawtooth', 0.1, -60);
    if (e.type === 'boss') {
      game.bossDead = true;
      game.shake = 8;
      toast('锦衣卫统领已退却');
      for (let i = 0; i < 24; i++) {
        game.particles.push({
          x: e.x, y: e.y - 20, vx: (Math.random() - 0.5) * 4,
          vy: -Math.random() * 3, life: 0.9, max: 0.9,
          color: i % 3 ? '#d9a13c' : '#f4e2b0', size: 2,
        });
      }
      SFX.gate();
    }
  }
}

function hurtPlayer(dmg, dir, silentKnock = false) {
  if (player.invuln > 0 && !silentKnock) return;
  game.hp -= dmg;
  player.invuln = 1.1;
  player.hitFlash = 0.2;
  game.shake = 5;
  SFX.hurt();
  if (!silentKnock) {
    player.vx = dir * 3.2 || (player.facing > 0 ? -3.2 : 3.2);
    player.vy = -3.6;
  }
  updateHUD();
  if (game.hp <= 0) {
    game.hp = 0;
    game.state = 'dead';
    game.deathTimer = 1.4;
    updateHUD();
  }
}

/* ---------------- 敌人 ---------------- */
function updateEnemies(dt) {
  for (const e of game.enemies) {
    if (e.flash > 0) e.flash -= dt;
    if (e.dead) { e.deadT -= dt; continue; }
    e.animT += dt;
    const dx = player.x - e.x;
    const dist = Math.abs(dx);
    const chaseRange = e.type === 'boss' ? 200 : 130;

    if (e.hurtT > 0) {
      e.hurtT -= dt;
      e.x += e.hurtDir * 1.6;
    } else if (dist < chaseRange) {
      e.dir = dx > 0 ? 1 : -1;
      e.x += e.dir * (e.type === 'boss' ? 0.85 : 0.95);
    } else {
      e.x += e.dir * e.speed;
      if (e.x < e.a) { e.x = e.a; e.dir = 1; }
      if (e.x > e.b) { e.x = e.b; e.dir = -1; }
    }
    e.x = clamp(e.x, e.a - 40, e.b + 40);

    // 接触伤害
    const eb = { x: e.x - e.w / 2, y: e.y - e.h, w: e.w, h: e.h };
    if (overlap(rectOf(player), eb)) {
      hurtPlayer(e.type === 'boss' ? 2 : 1, dx > 0 ? -1 : 1);
    }
  }
  game.enemies = game.enemies.filter((e) => !(e.dead && e.deadT <= 0));
}

/* ---------------- 机关更新 ---------------- */
function updateTraps(dt) {
  const p = player;
  for (const t of game.traps) {
    if (t.type === 'flame') {
      t.t += dt;
      const cyc = t.t % t.period;
      const on = cyc > t.delay && cyc < t.delay + 0.62;
      if (on && !t.on) SFX.tone(120, 0.18, 'sawtooth', 0.05, 90);
      t.on = on;
      t.k = on ? Math.min(1, (cyc - t.delay) * 7) : 0;

    } else if (t.type === 'fall') {
      if (t.state === 'wait') {
        if (Math.abs(p.x - t.x) < 30 && p.y > t.y0 + 40) {
          t.state = 'shake';
          t.timer = 0.24;
          SFX.tone(90, 0.12, 'square', 0.05, -30);
        }
      } else if (t.state === 'shake') {
        t.timer -= dt;
        if (t.timer <= 0) { t.state = 'drop'; t.vy = 0.8; }
      } else if (t.state === 'drop') {
        t.vy = Math.min(t.vy + 0.5, 7);
        t.y += t.vy;
        const landY = GROUND_Y - t.h;
        if (t.y >= landY) {
          t.y = landY;
          t.state = 'land';
          t.timer = 0.85;
          game.shake = Math.max(game.shake, 2.6);
          SFX.noise(0.16, 0.16, 420);
          for (let i = 0; i < 10; i++) {
            game.particles.push({
              x: t.x + (Math.random() - 0.5) * 18, y: t.y + t.h - 2,
              vx: (Math.random() - 0.5) * 2.2, vy: -Math.random() * 1.8,
              life: 0.45, max: 0.45, color: i % 2 ? '#d9a13c' : '#8a6a34', size: 2,
            });
          }
        }
      } else if (t.state === 'land') {
        t.timer -= dt;
        if (t.timer <= 0) { t.state = 'wait'; t.y = t.y0; t.vy = 0; }
      }

    } else if (t.type === 'crumble') {
      if (t.state === 'solid') {
        if (p.groundPlat === t.plat) {
          t.timer += dt;
          if (t.timer > 0.62) {
            t.state = 'gone';
            t.respawn = 2.6;
            SFX.noise(0.2, 0.13, 500);
            for (let i = 0; i < 9; i++) {
              game.particles.push({
                x: t.x + Math.random() * t.w, y: t.y + 4,
                vx: (Math.random() - 0.5) * 1.2, vy: Math.random() * 1.2,
                life: 0.7, max: 0.7, color: i % 2 ? '#c8a24e' : '#7d6532', size: 2,
              });
            }
          }
        } else {
          t.timer = Math.max(0, t.timer - dt * 0.7);
        }
      } else {
        t.respawn -= dt;
        if (t.respawn <= 0) { t.state = 'solid'; t.timer = 0; }
      }

    } else if (t.type === 'mover') {
      t.t += dt * t.speed;
      const off = Math.sin(t.t) * t.range;
      const nx = t.axis === 'x' ? t.x0 + off : t.x0;
      const ny = t.axis === 'y' ? t.y0 + off : t.y0;
      t.dx = nx - t.x;
      t.dy = ny - t.y;
      t.x = nx;
      t.y = ny;
      t.plat.x = nx;
      t.plat.y = ny;
      if (p.groundPlat === t.plat) {
        p.x += t.dx;
        p.y += t.dy;
      }
    }
  }
}

function trapHit() {
  const pr = rectOf(player);
  for (const t of game.traps) {
    if (t.type === 'spike') {
      if (overlap(pr, { x: t.x, y: t.y - t.h, w: t.w, h: t.h })) {
        hurtPlayer(1, player.x < t.x + t.w / 2 ? -1 : 1);
      }
    } else if (t.type === 'flame' && t.on) {
      const hh = t.col * (0.6 + 0.4 * t.k);
      if (overlap(pr, { x: t.x - 8, y: t.y - hh, w: 16, h: hh })) {
        hurtPlayer(1, player.x < t.x ? -1 : 1);
      }
    } else if (t.type === 'fall' && t.state === 'drop') {
      if (overlap(pr, { x: t.x - t.w / 2, y: t.y, w: t.w, h: t.h })) {
        hurtPlayer(1, player.x < t.x ? -1 : 1);
      }
    }
  }
}

/* ---------------- 拾取与推进 ---------------- */
function updatePickups(dt) {
  const pr = rectOf(player);
  for (const s of game.shardsList) {
    if (s.got) continue;
    s.phase += dt * 3;
    const box = { x: s.x - 8, y: s.y - 8, w: 16, h: 20 };
    if (overlap(pr, box)) {
      s.got = true;
      game.shards++;
      SFX.pickup();
      toast(`凤钗碎片  ${game.shards} / ${game.shardTotal}`);
      for (let i = 0; i < 8; i++) {
        game.particles.push({
          x: s.x, y: s.y, vx: (Math.random() - 0.5) * 2,
          vy: -Math.random() * 2 - 0.4, life: 0.6, max: 0.6,
          color: '#ffe9a8', size: 2,
        });
      }
      updateHUD();
    }
  }
  for (const h of game.heartsList) {
    if (h.got) continue;
    const box = { x: h.x - 8, y: h.y - 10, w: 16, h: 18 };
    if (overlap(pr, box)) {
      h.got = true;
      game.hp = Math.min(MAX_HP, game.hp + 1);
      SFX.pickup();
      toast('拾得金创药  +1');
      updateHUD();
    }
  }

  // 检查点
  const cp = game.level.checkpoint;
  if (cp && player.x > cp.x && game.checkpoint.x < cp.x) {
    game.checkpoint = { x: cp.x, y: cp.y };
    toast('已记下足迹 · 续命于此');
    SFX.tone(660, 0.2, 'sine', 0.07);
  }

  // 宫门
  const gate = game.level.gate;
  if (gate) {
    const gx = gate.x;
    if (Math.abs(player.x - gx) < 40) {
      if (game.shards >= game.shardTotal) {
        if (game.state === 'play') {
          game.state = 'transition';
          game.fade = 0;
          SFX.gate();
          toast('宫门开启 · 前往天坛');
        }
      } else if (!game.gateHintT || game.time - game.gateHintT > 3) {
        game.gateHintT = game.time;
        toast(`宫门未开 · 还差 ${game.shardTotal - game.shards} 枚凤钗碎片`);
      }
    }
  }

  // 公主
  const pr2 = game.level.princess;
  if (pr2 && game.bossDead && Math.abs(player.x - pr2.x) < 34) {
    if (game.state === 'play') {
      game.state = 'ending';
      game.endTimer = 0;
      SFX.win();
      showEnding();
    }
  }
}

function spawnDust(x, y, n) {
  for (let i = 0; i < n; i++) {
    game.particles.push({
      x: x + (Math.random() - 0.5) * 8, y: y - 1,
      vx: (Math.random() - 0.5) * 1.2, vy: -Math.random() * 0.6,
      life: 0.3, max: 0.3, color: '#e8dcc2', size: 2,
    });
  }
}

/* ---------------- 粒子 ---------------- */
function updateParticles(dt) {
  for (const p of game.particles) {
    p.life -= dt;
    p.x += p.vx; p.y += p.vy;
    p.vy += 0.12;
  }
  game.particles = game.particles.filter((p) => p.life > 0);
}

/* ---------------- 绘制 ---------------- */
function drawAmbient(cam, camY) {
  // 浮尘 / 落花
  const t = game.time;
  for (let i = 0; i < 18; i++) {
    const seed = i * 37.7;
    const px = ((seed * 13 + t * (6 + (i % 5) * 3) - cam * 0.9) % (CW + 60) + CW + 60) % (CW + 60) - 30;
    const py = ((seed * 7 + t * (10 + (i % 4) * 6)) % (CH + 40) + CH + 40) % (CH + 40) - 20;
    const a = 0.20 + ((i % 3) * 0.10);
    ctx.fillStyle = i % 3 === 0 ? `rgba(255,232,180,${a})` : `rgba(255,255,255,${a * 0.8})`;
    ctx.fillRect(Math.round(px), Math.round(py), i % 4 === 0 ? 2 : 1, 1);
  }
}

function drawWorld() {
  const cam = Math.round(game.cam);
  const camY = Math.round(game.camY);
  const level = game.level;

  /* ---- 天空与远景（视差） ---- */
  BG.drawSky(ctx, CW, CH, camY, level.bg);
  BG.drawClouds(ctx, game.cam, camY, game.time, CW, level.bg);
  BG.drawBirds(ctx, game.cam, camY, game.time, CW);
  // 远景只在水平方向上明显位移，竖直方向几乎不动（否则升镜头会露出雾墙）
  drawParallax(game.layers.mountains, cam, camY, 0.05, 0.015);
  drawParallax(game.layers.far, cam, camY, 0.09, 0.025);
  drawParallax(game.layers.city, cam, camY, 0.16, 0.06);
  drawParallax(game.layers.mid, cam, camY, 0.34, 0.12);

  /* ---- 世界层 ---- */
  ctx.save();
  ctx.translate(0, -camY);

  ctx.drawImage(game.staticCanvas, cam, camY - level.bgTop, CW, CH, 0, camY, CW, CH);

  // 水面
  const wf = Math.floor(game.time * 4) % 3;
  const waterImg = [IMG.water0, IMG.water1, IMG.water2][wf];
  for (const [a, b] of level.gaps) {
    const x0 = Math.max(a, cam - 16), x1 = Math.min(b, cam + CW + 16);
    if (x1 <= x0) continue;
    ctx.fillStyle = '#1b4557';
    ctx.fillRect(x0 - cam, GROUND_Y, x1 - x0, level.bgBottom - GROUND_Y);
    for (let x = x0; x < x1; x += 16) {
      for (let y = GROUND_Y; y < GROUND_Y + 32; y += 16) {
        ctx.drawImage(waterImg, Math.round(x - cam), y);
      }
    }
    ctx.fillStyle = 'rgba(10,30,40,0.35)';
    ctx.fillRect(x0 - cam, GROUND_Y + 32, x1 - x0, 120);
    ctx.fillStyle = 'rgba(28,18,16,0.55)';
    ctx.fillRect(x0 - cam, GROUND_Y, 3, 120);
    ctx.fillRect(x1 - cam - 3, GROUND_Y, 3, 120);
    ctx.fillStyle = 'rgba(255,255,255,0.16)';
    ctx.fillRect(x0 - cam + 3, GROUND_Y, x1 - x0 - 6, 1);
  }

  // 机关
  drawTraps(cam);

  // 凤钗碎片
  for (const sh of game.shardsList) {
    if (sh.got) continue;
    const bob = Math.sin(sh.phase) * 3;
    const sx = Math.round(sh.x - cam), sy = Math.round(sh.y + bob);
    if (sx < -30 || sx > CW + 30) continue;
    const img = (Math.floor(game.time * 8) % 2) ? IMG.shard : IMG.shard2;
    const rg = ctx.createRadialGradient(sx + 6, sy + 6, 0, sx + 6, sy + 6, 18);
    rg.addColorStop(0, 'rgba(255,236,170,0.55)');
    rg.addColorStop(1, 'rgba(255,220,140,0)');
    ctx.fillStyle = rg;
    ctx.fillRect(sx - 12, sy - 12, 36, 36);
    ctx.drawImage(img, sx, sy);
  }

  // 金创药
  for (const h of game.heartsList) {
    if (h.got) continue;
    const bob = Math.sin(game.time * 3 + h.x) * 2;
    const sx = Math.round(h.x - cam), sy = Math.round(h.y + bob);
    if (sx < -20 || sx > CW + 20) continue;
    const rg = ctx.createRadialGradient(sx + 5, sy + 4, 0, sx + 5, sy + 4, 14);
    rg.addColorStop(0, 'rgba(255,180,180,0.45)');
    rg.addColorStop(1, 'rgba(255,120,120,0)');
    ctx.fillStyle = rg;
    ctx.fillRect(sx - 9, sy - 10, 28, 28);
    ctx.drawImage(IMG.heart, sx, sy);
  }

  // 公主
  const pr = level.princess;
  if (pr) {
    const f = Math.floor(game.time * 2) % 2;
    const img = IMG.princess;
    const sx = Math.round(pr.x - cam - 16), sy = Math.round(pr.y - 48);
    const rg = ctx.createRadialGradient(sx + 16, sy + 24, 0, sx + 16, sy + 24, 40);
    rg.addColorStop(0, 'rgba(255,226,170,0.38)');
    rg.addColorStop(1, 'rgba(255,200,120,0)');
    ctx.fillStyle = rg;
    ctx.fillRect(sx - 24, sy - 16, 80, 88);
    ctx.drawImage(img, f * 32, 0, 32, 48, sx, sy, 32, 48);
  }

  // 敌人
  for (const e of game.enemies) drawEnemy(e, cam);

  // 玩家
  drawPlayer(cam);

  // 粒子
  for (const p of game.particles) {
    const a = clamp(p.life / p.max, 0, 1);
    ctx.globalAlpha = a;
    ctx.fillStyle = p.color;
    ctx.fillRect(Math.round(p.x - cam), Math.round(p.y), p.size, p.size);
  }
  ctx.globalAlpha = 1;
  ctx.restore();

  // 空气感
  drawAmbient(cam, camY);

  // 暗角
  const vg = ctx.createRadialGradient(CW / 2, CH / 2, 130, CW / 2, CH / 2, 320);
  vg.addColorStop(0, 'rgba(0,0,0,0)');
  vg.addColorStop(1, 'rgba(26,14,18,0.30)');
  ctx.fillStyle = vg;
  ctx.fillRect(0, 0, CW, CH);
}

/* ---------------- 机关绘制 ---------------- */
function rpx(x, y, w, h, col) {
  ctx.fillStyle = col;
  ctx.fillRect(Math.round(x), Math.round(y), Math.max(1, Math.round(w)), Math.max(1, Math.round(h)));
}

function drawSpikes(t, cam) {
  const x0 = Math.round(t.x - cam), y = Math.round(t.y);
  // 铜座
  rpx(x0 - 3, y - 5, t.w + 6, 5, '#3d2a12');
  rpx(x0 - 3, y - 5, t.w + 6, 1, '#8a6a2a');
  rpx(x0 - 1, y - 4, t.w + 2, 2, '#6b5020');
  for (let bx = x0 + 3; bx < x0 + t.w - 3; bx += 8) {
    for (let i = 0; i < 11; i++) {
      const ww = Math.max(1, Math.round(7 - i * 0.55));
      const off = Math.round((7 - ww) / 2);
      const col = i > 8 ? '#f0d68e' : i > 5 ? '#c9a24a' : i > 2 ? '#a37f34' : '#7d6024';
      rpx(bx + off, y - 5 - i, ww, 1, col);
    }
    rpx(bx + 3, y - 14, 1, 2, '#f8ecbe');
    rpx(bx + 5, y - 8, 1, 4, 'rgba(48,30,10,0.6)');
  }
}

function drawFlame(t, cam, time) {
  const x = Math.round(t.x - cam), y = Math.round(t.y);
  // 石座 + 铜盆
  rpx(x - 9, y - 7, 18, 7, '#57493a');
  rpx(x - 9, y - 7, 18, 1, '#7d6d58');
  rpx(x - 12, y - 16, 24, 9, '#6b4a1e');
  rpx(x - 12, y - 16, 24, 2, '#b8923f');
  rpx(x - 12, y - 16, 3, 9, '#8a6428');
  rpx(x - 12, y - 8, 24, 1, '#3a2a12');
  rpx(x - 9, y - 14, 18, 3, '#33200e');
  // 炭火
  const ember = 0.55 + Math.sin(time * 9 + t.x) * 0.2;
  rpx(x - 7, y - 13, 14, 2, `rgba(226,96,40,${ember})`);
  rpx(x - 4, y - 14, 8, 1, `rgba(255,196,90,${ember})`);

  if (t.k > 0) {
    const hh = Math.round(t.col * (0.55 + 0.45 * t.k));
    const g = ctx.createRadialGradient(x, y - 16 - hh * 0.4, 2, x, y - 16 - hh * 0.4, 30 + hh * 0.4);
    g.addColorStop(0, 'rgba(255,190,90,0.42)');
    g.addColorStop(1, 'rgba(255,140,40,0)');
    ctx.fillStyle = g;
    ctx.fillRect(x - 42, y - 16 - hh - 22, 84, hh + 60);
    for (let i = 0; i < hh; i++) {
      const p = i / hh;
      const w = Math.max(1, (1 - p * 0.85) * 11 + 1);
      const wob = Math.sin(time * 20 + i * 0.75) * (1 - p) * 1.6;
      const col = p < 0.22 ? '#fff6c8' : p < 0.5 ? '#ffc44e' : p < 0.8 ? '#f08a2a' : '#d2541c';
      rpx(x - w / 2 + wob, y - 14 - i, w, 1, col);
    }
    // 火星
    for (let i = 0; i < 3; i++) {
      const k = (time * 2.2 + i * 0.7) % 1;
      rpx(x + Math.sin(time * 6 + i * 2) * 7, y - 16 - hh * k - 4, 1, 1, `rgba(255,210,120,${1 - k})`);
    }
  }
}

function drawFallTile(t, cam) {
  const x = Math.round(t.x - cam);
  // 落影（提示）
  const prog = t.state === 'wait' ? 0 : 1;
  if (t.state !== 'wait') {
    const hgt = clamp((GROUND_Y - t.y) / 240, 0, 1);
    ctx.globalAlpha = 0.16 + hgt * 0.24;
    ctx.fillStyle = '#180f12';
    ctx.beginPath();
    ctx.ellipse(x, GROUND_Y - 2, 9 + hgt * 4, 3, 0, 0, Math.PI * 2);
    ctx.fill();
    ctx.globalAlpha = 1;
  }
  if (t.state === 'wait') return;
  const shake = t.state === 'shake' ? Math.round((Math.random() - 0.5) * 2) : 0;
  const y = Math.round(t.state === 'land' ? GROUND_Y - t.h : t.y);
  const w = t.w;
  // 琉璃瓦块
  rpx(x - w / 2 + shake, y, w, 4, '#e0ac48');
  rpx(x - w / 2 + shake, y, w, 1, '#f8dc90');
  rpx(x - w / 2 + shake, y + 4, w, 4, '#c08b2c');
  rpx(x - w / 2 + shake, y + 8, w, 4, '#8f6418');
  rpx(x - w / 2 + shake, y + 12, w, 3, '#5d3f0e');
  for (let i = 1; i < 3; i++) rpx(x - w / 2 + (w / 3) * i + shake, y, 1, 6, 'rgba(126,86,20,0.55)');
  rpx(x - w / 2 + 2 + shake, y + 2, 2, 1, '#fff0bc');
}

function drawCrumbleTile(t, cam, time) {
  const gone = t.state === 'gone';
  const x = Math.round(t.x - cam);
  const shake = (!gone && t.timer > 0.2) ? Math.round((Math.random() - 0.5) * 2.2) : 0;
  const y = Math.round(t.y);
  const w = t.w;
  if (gone) {
    // 虚影：提示会复原
    const a = 0.16 + Math.sin(time * 6) * 0.06;
    ctx.globalAlpha = a;
    rpx(x, y, w, 3, '#c9c1ad');
    ctx.globalAlpha = a * 0.6;
    rpx(x + 3, y + 3, w - 6, 4, '#9c9482');
    ctx.globalAlpha = 1;
    return;
  }
  // 琉璃瓦面（比静态平台更薄，让人看出是临时落脚点）
  for (let bx = x; bx < x + w; bx += 6) {
    rpx(bx + shake, y, 5, 3, '#e6b34c');
    rpx(bx + shake, y, 5, 1, '#f9dd95');
  }
  rpx(x + shake, y + 3, w, 3, '#c08b2c');
  rpx(x + shake, y + 6, w, 2, '#7d5a1c');
  rpx(x + shake, y + 8, w - 2, 1, 'rgba(42,28,10,0.5)');
  // 裂缝：越站越明显
  const c = Math.min(1, t.timer / 0.6);
  if (c > 0.1) {
    rpx(x + w * 0.3 + shake, y, 1, 4 + c * 4, 'rgba(40,26,10,0.75)');
    rpx(x + w * 0.62 + shake, y + 1, 1, 3 + c * 4, 'rgba(40,26,10,0.7)');
    if (c > 0.55) {
      rpx(x + w * 0.46 + shake, y + 2, 2, 2, 'rgba(30,20,8,0.8)');
      rpx(x + w * 0.75 + shake, y, 1, 3, 'rgba(30,20,8,0.7)');
    }
  }
}

function drawMover(t, cam, time) {
  const x = Math.round(t.x - cam);
  const y = Math.round(t.y);
  const w = t.w;
  // 影
  ctx.globalAlpha = 0.16;
  ctx.fillStyle = '#180f12';
  ctx.beginPath();
  ctx.ellipse(x + w / 2, y + 16, w * 0.42, 3, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.globalAlpha = 1;
  // 台面（青铜）
  rpx(x, y, w, 2, '#d7b160');
  rpx(x, y, w, 1, '#f3dda0');
  rpx(x, y + 2, w, 4, '#8a6a2a');
  rpx(x + 1, y + 6, w - 2, 3, '#5f471c');
  rpx(x + 1, y + 8, w - 2, 1, 'rgba(30,20,8,0.55)');
  // 云纹
  for (let i = 0; i < w - 10; i += 12) {
    const cx = x + 5 + i;
    rpx(cx, y + 3, 3, 1, '#e0c274');
    rpx(cx + 3, y + 4, 2, 1, '#c9a44e');
    rpx(cx + 5, y + 3, 2, 1, '#e0c274');
  }
  // 两端铜环
  rpx(x - 1, y + 2, 2, 5, '#6a4f1c');
  rpx(x + w - 1, y + 2, 2, 5, '#6a4f1c');
  // 悬着的流苏
  const sway = Math.sin(time * 3 + t.x) * 1;
  for (const px0 of [x + 4, x + w - 5]) {
    rpx(px0 + sway, y + 9, 1, 3, '#a8202a');
    rpx(px0 + sway, y + 12, 1, 2, '#c23a34');
  }
}

function drawTraps(cam) {
  const time = game.time;
  for (const t of game.traps) {
    if (t.type === 'spike') drawSpikes(t, cam);
    else if (t.type === 'flame') drawFlame(t, cam, time);
    else if (t.type === 'fall') drawFallTile(t, cam);
    else if (t.type === 'crumble') drawCrumbleTile(t, cam, time);
    else if (t.type === 'mover') drawMover(t, cam, time);
  }
}

function drawPlayer(cam) {
  const p = player;
  const sets = {
    idle: [0, 1, 2, 3], run: [4, 5, 6, 7],
    jump: [10], fall: [11], attack: [12, 13, 14],
  };
  const frames = sets[p.anim] || sets.idle;
  let idx;
  if (p.anim === 'attack') {
    const t = 1 - p.attackT / 0.34;
    idx = frames[Math.min(2, Math.floor(t * 3))];
  } else {
    idx = frames[Math.floor(p.animT) % frames.length];
  }
  const img = IMG.hero;
  const sw = 36, sh = 48;
  const dx = Math.round(p.x - cam) - 18;
  const dy = Math.round(p.y - 48);

  // 影子
  ctx.globalAlpha = 0.22;
  ctx.fillStyle = '#1a0f12';
  ctx.beginPath();
  ctx.ellipse(Math.round(p.x - cam), p.y - 1, 10, 3, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.globalAlpha = 1;

  ctx.save();
  if (p.invuln > 0 && Math.floor(game.time * 20) % 2 === 0) ctx.globalAlpha = 0.55;
  if (p.facing < 0) {
    ctx.translate(dx + sw, dy);
    ctx.scale(-1, 1);
    ctx.drawImage(img, idx * sw, 0, sw, sh, 0, 0, sw, sh);
  } else {
    ctx.drawImage(img, idx * sw, 0, sw, sh, dx, dy, sw, sh);
  }
  ctx.restore();

  // 挥剑残影
  if (p.attackT > 0.08 && p.attackT < 0.28) {
    const t = (0.28 - p.attackT) / 0.2;
    ctx.save();
    ctx.globalAlpha = 0.5 * (1 - t);
    ctx.strokeStyle = '#fff6c9';
    ctx.lineWidth = 2;
    ctx.beginPath();
    const cx = p.x - cam + p.facing * 16;
    ctx.arc(cx, p.y - 26, 24, p.facing > 0 ? -0.7 : Math.PI + 0.7, p.facing > 0 ? 0.7 : Math.PI - 0.7, p.facing < 0);
    ctx.stroke();
    ctx.restore();
  }
}

function drawEnemy(e, cam) {
  const img = e.type === 'boss' ? IMG.boss : IMG.guard;
  const cw = e.type === 'boss' ? 48 : 32;
  const chh = e.type === 'boss' ? 56 : 34;
  const frames = e.dead ? [0] : [0, 1, 2, 3];
  const idx = e.dead ? 0 : frames[Math.floor(e.animT * 6) % 4];
  const dx = Math.round(e.x - cam) - cw / 2;
  const dy = Math.round(e.y - chh);

  // 影子
  ctx.globalAlpha = 0.2;
  ctx.fillStyle = '#1a0f12';
  ctx.beginPath();
  ctx.ellipse(Math.round(e.x - cam), e.y - 1, e.type === 'boss' ? 14 : 9, 3, 0, 0, Math.PI * 2);
  ctx.fill();
  ctx.globalAlpha = 1;

  ctx.save();
  if (e.dead) {
    ctx.globalAlpha = clamp(e.deadT / 0.5, 0, 1);
  }
  if (e.dir < 0) {
    ctx.translate(dx + cw, dy);
    ctx.scale(-1, 1);
    if (e.flash > 0) ctx.filter = 'brightness(2.4)';
    ctx.drawImage(img, idx * cw, 0, cw, chh, 0, 0, cw, chh);
  } else {
    if (e.flash > 0) ctx.filter = 'brightness(2.4)';
    ctx.drawImage(img, idx * cw, 0, cw, chh, dx, dy, cw, chh);
  }
  ctx.restore();

  // 血条（受伤后显示）
  if (!e.dead && e.hp < e.maxHp) {
    const w = e.type === 'boss' ? 40 : 24;
    const bx = Math.round(e.x - cam) - w / 2;
    const by = dy - 8;
    ctx.fillStyle = 'rgba(30,15,18,0.75)';
    ctx.fillRect(bx - 1, by - 1, w + 2, 5);
    ctx.fillStyle = e.type === 'boss' ? '#e0653c' : '#d94a3a';
    ctx.fillRect(bx, by, Math.round(w * Math.max(0, e.hp) / e.maxHp), 3);
  }
}

/* ---------------- 主循环 ---------------- */
let last = 0;
let acc = 0;
const STEP = 1 / 60;

function frame(now) {
  requestAnimationFrame(frame);
  if (!last) last = now;
  let dt = (now - last) / 1000;
  last = now;
  if (dt > 0.1) dt = 0.1;
  acc += dt;

  while (acc >= STEP) {
    update(STEP);
    acc -= STEP;
  }
  render();
}

function update(dt) {
  game.time += dt;
  if (game.shake > 0) game.shake = Math.max(0, game.shake - dt * 22);

  if (game.state === 'play') {
    updateTraps(dt);
    updatePlayer(dt);
    trapHit();
    updateEnemies(dt);
    updatePickups(dt);
  } else if (game.state === 'transition') {
    game.fade = Math.min(1, game.fade + dt * 1.6);
    updatePlayer(dt);
    if (game.fade >= 1 && !game.switched) {
      game.switched = true;
      setTimeout(() => {
        loadLevel(1);
        game.state = 'play';
        game.fade = 0;
        game.switched = false;
        setChapter('第二章 · 天坛', '击退锦衣卫统领，救出晶晶姐');
        toast('天坛 · 祈年殿在前方');
      }, 260);
    }
  } else if (game.state === 'dead') {
    game.deathTimer -= dt;
    if (game.deathTimer <= 0) {
      game.hp = MAX_HP;
      player.x = game.checkpoint.x;
      player.y = game.checkpoint.y;
      player.vx = 0; player.vy = 0;
      player.invuln = 1.4;
      game.state = 'play';
      updateHUD();
      toast('重整衣冠 · 再来');
    }
  } else if (game.state === 'ending') {
    game.endTimer += dt;
  }

  updateParticles(dt);

  // 相机
  if (game.level) {
    const target = clamp(player.x - CW * 0.42 + player.facing * 26, 0, game.level.width - CW);
    game.cam = lerp(game.cam, target, 1 - Math.pow(0.001, dt));
    game.cam = clamp(game.cam, 0, game.level.width - CW);

    const tY = clamp(player.y - 196, game.level.camMinY, 0);
    game.camY = lerp(game.camY, tY, 1 - Math.pow(0.004, dt));
  }
}

function render() {
  if (location.search.includes('debug')) {
    document.title = `${game.state} x=${Math.round(player.x)} y=${Math.round(player.y)} hp=${game.hp} shards=${game.shards}/${game.shardTotal} foes=${game.enemies.filter(e=>!e.dead).length} boss=${game.bossDead}`;
  }
  ctx.save();
  let sx = 0, sy = 0;
  if (game.shake > 0.2) {
    sx = (Math.random() - 0.5) * game.shake;
    sy = (Math.random() - 0.5) * game.shake;
  }
  ctx.translate(Math.round(sx), Math.round(sy));
  if (game.level) drawWorld();
  ctx.restore();

  if (game.state === 'transition' || game.fade > 0) {
    ctx.fillStyle = `rgba(10,7,10,${game.fade})`;
    ctx.fillRect(0, 0, CW, CH);
  }
  if (game.state === 'dead') {
    ctx.fillStyle = `rgba(80,10,14,${clamp((1.4 - game.deathTimer) * 0.5, 0, 0.45)})`;
    ctx.fillRect(0, 0, CW, CH);
  }
}

/* ---------------- HUD / UI ---------------- */
const heartsEl = document.getElementById('hearts');
const shardEl = document.getElementById('shards');
const shardIcon = document.getElementById('shardIcon');
const chapterEl = document.getElementById('chapter');
const objectiveEl = document.getElementById('objective');
const toastEl = document.getElementById('toast');
const hudEl = document.getElementById('hud');
const screenEl = document.getElementById('screen');
const endingEl = document.getElementById('ending');

const heartImgs = [];
for (let i = 0; i < MAX_HP; i++) {
  const im = document.createElement('img');
  im.className = 'heart';
  im.src = 'assets/ui_heart.png';
  heartsEl.appendChild(im);
  heartImgs.push(im);
}

function updateHUD() {
  document.querySelector('.hud-right').style.display = game.shardTotal ? 'flex' : 'none';
  for (let i = 0; i < MAX_HP; i++) {
    heartImgs[i].src = i < game.hp ? 'assets/ui_heart.png' : 'assets/ui_heart_empty.png';
  }
  shardEl.textContent = `${game.shards} / ${game.shardTotal}`;
  shardIcon.style.opacity = game.shards > 0 ? '1' : '0.45';
}

let toastTimer = 0;
function toast(text) {
  toastEl.textContent = text;
  toastEl.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toastEl.classList.remove('show'), 1900);
}

function setChapter(name, obj) {
  chapterEl.textContent = name;
  objectiveEl.textContent = obj;
}

function showEnding() {
  endingEl.classList.remove('hidden');
  hudEl.classList.add('hidden');
}

function startGame() {
  SFX.init();
  screenEl.classList.add('hidden');
  hudEl.classList.remove('hidden');
  game.state = 'play';
  loadLevel(0);
  setChapter(LEVELS[0].name, LEVELS[0].objective);
  game.played = true;
}

document.getElementById('startBtn').addEventListener('click', startGame);
document.getElementById('againBtn').addEventListener('click', () => {
  endingEl.classList.add('hidden');
  game.state = 'play';
  loadLevel(0);
  hudEl.classList.remove('hidden');
  setChapter(LEVELS[0].name, LEVELS[0].objective);
});

/* 触屏控制 */
document.querySelectorAll('[data-touch]').forEach((btn) => {
  const k = btn.dataset.touch;
  const on = (e) => { e.preventDefault(); touch[k] = true; if (k === 'jump') jumpBuffer = 0.14; if (k === 'attack') attackBuffer = 0.16; SFX.init(); };
  const off = (e) => { e.preventDefault(); touch[k] = false; };
  btn.addEventListener('touchstart', on, { passive: false });
  btn.addEventListener('touchend', off, { passive: false });
  btn.addEventListener('touchcancel', off, { passive: false });
  btn.addEventListener('mousedown', on);
  btn.addEventListener('mouseup', off);
  btn.addEventListener('mouseleave', off);
});

/* 启动 */
window.addEventListener('error', (e) => { document.title = 'ERR ' + e.message; });

loadAll().then(() => {
  loadLevel(0);
  game.state = 'title';
  setChapter(LEVELS[0].name, LEVELS[0].objective);

  const q = new URLSearchParams(location.search);
  if (q.get('play')) {
    startGame();
    if (q.get('ch') === '2') {
      loadLevel(1);
      setChapter(LEVELS[1].name, LEVELS[1].objective);
    }
    if (q.get('shards')) { game.shards = parseInt(q.get('shards'), 10) || 0; updateHUD(); }
    if (q.get('bossdead')) {
      game.bossDead = true;
      game.enemies = game.enemies.filter((e) => e.type !== 'boss');
    }
    if (q.get('y')) player.y = parseFloat(q.get('y'));
    if (q.get('x')) {
      player.x = parseFloat(q.get('x'));
      game.cam = clamp(player.x - CW * 0.42, 0, game.level.width - CW);
    }
  }
  requestAnimationFrame(frame);
});
