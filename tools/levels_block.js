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
      { type: 'crumble', x: 1332, y: 96, w: 50 },
      { type: 'crumble', x: 2328, y: 112, w: 52 },
      { type: 'crumble', x: 3608, y: 100, w: 54 },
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
      stoneLamps: [640, 1660, 2760, 3720],
    },
  },
  {
    id: 2,
    name: '第二章 · 天坛',
    objective: '穿过长廊机关，登上圜丘坛三层，击退统领救出公主',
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
      { x: 1880, y: 124, w: 64, kind: 'stone' },
      { x: 2000, y: 158, w: 74, kind: 'stone' },
      { x: 2160, y: 100, w: 58, kind: 'stone' },
      { x: 2300, y: 132, w: 62, kind: 'stone' },
      { x: 2420, y: 160, w: 70, kind: 'stone' },
    ],
    hazards: [
      { type: 'spike', x: 512, w: 48 },
      { type: 'spike', x: 2528, w: 44 },
      { type: 'spike', x: 3050, w: 52 },
      { type: 'flame', x: 1726, period: 2.4, delay: 0.3, col: 54 },
      { type: 'flame', x: 2560, period: 2.2, delay: 1.0, col: 52 },
      { type: 'fall', x: 1840, y: -40, w: 22 },
      { type: 'fall', x: 2340, y: -30, w: 22 },
      { type: 'crumble', x: 1452, y: 96, w: 52 },
      { type: 'crumble', x: 1980, y: 88, w: 50 },
      { type: 'mover', x: 1350, y: 100, w: 58, axis: 'x', range: 70, speed: 1.0, phase: 0.4 },
      { type: 'mover', x: 2080, y: 62, w: 56, axis: 'y', range: 48, speed: 0.9, phase: 1.2 },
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
    princess: { x: 3260, y: 80 },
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
