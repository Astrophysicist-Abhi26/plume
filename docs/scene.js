/* Plume: the animations, all plain canvas. Drawings and toy models, not data.
   #meadow  behind the page: flowers giving off odour plumes, a plain tiger butterfly that visits them and unrolls its tongue,
            a mouse that runs along the ground and stops to sniff, and crawling cells on a persistent random walk
   #ring    around the avatar: a pretend olfactory bulb. Each breath lights a pattern of glomeruli and sends spikes inwards
   #spikes  the bench: sixteen toy neurons that respond to odour, to air pressure, or to both, in step with breathing
   Everything holds still for prefers-reduced-motion and pauses when the tab is hidden. */
(function () {
  "use strict";
  const $ = (s) => document.querySelector(s), TAU = Math.PI * 2;
  const still = () => !!(window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches);
  const dark = () => {
    const t = document.documentElement.dataset.theme;
    return t ? t === "dark" : !(window.matchMedia && matchMedia("(prefers-color-scheme: light)").matches);
  };
  const ctxOf = (c) => { try { return c && c.getContext ? c.getContext("2d") : null; } catch (e) { return null; } };
  const rnd = (a, b) => a + Math.random() * (b - a), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const gauss = () => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(TAU * Math.random());
  const INK = "#0c2b33", TIGER = "#ff8a2e", POLLEN = "#ffcf52", LEAF = "#6fdc98", AIR = "#8fd6ff", ROSE = "#ff7f8e";
  const oval = (g, x, y, a, b, rot, fill, line) => { g.beginPath(); g.ellipse(x, y, a, b, rot || 0, 0, TAU); g.fillStyle = fill; g.fill(); if (line) { g.lineWidth = line; g.strokeStyle = INK; g.stroke(); } };
  const pen = (g, d, fill, line, col) => { const p = new Path2D(d); if (fill) { g.fillStyle = fill; g.fill(p); } if (line) { g.lineWidth = line; g.strokeStyle = col || INK; g.stroke(p); } };

  // ── the meadow ───────────────────────────────────────────────────────────
  const M = { w: 0, h: 0, t: 0, flowers: [], puffs: [], cells: [], fly: null, mouse: null, dust: [] };
  function build() {
    const c = $("#meadow"), g = ctxOf(c);
    if (!g) return;
    const dpr = Math.min(1.5, window.devicePixelRatio || 1), W = (M.w = innerWidth), H = (M.h = innerHeight), wide = W > 860;
    c.width = W * dpr; c.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0);
    const F = (x, up, s, col) => ({ x: x * W, y: H - up, s, col, p: rnd(0, TAU), next: rnd(0, 0.5) });
    M.flowers = wide
      ? [F(0.025, 150, 1.15, ROSE), F(0.085, 95, 0.85, POLLEN), F(0.93, 175, 1.2, TIGER), F(0.985, 105, 0.95, ROSE), F(0.875, 80, 0.75, AIR), F(0.145, 62, 0.6, TIGER)]
      : [F(0.05, 104, 0.72, ROSE), F(0.94, 128, 0.78, TIGER), F(0.17, 64, 0.5, POLLEN), F(0.8, 62, 0.5, AIR)];
    M.puffs = [];
    M.dust = Array.from({ length: wide ? 46 : 22 }, () => ({ x: Math.random() * W, y: Math.random() * H, r: rnd(0.7, 2.2), p: rnd(0, TAU) }));
    M.cells = (wide ? [[0.03, 0.3], [0.97, 0.34], [0.975, 0.62], [0.02, 0.6]] : [[0.95, 0.34], [0.04, 0.56]]).map(([x, y], i) => ({ x: x * W, y: y * H, hx: x * W, hy: y * H, a: rnd(0, TAU), v: rnd(9, 15), r: (wide ? 25 : 17) * rnd(0.85, 1.15), col: [LEAF, AIR, ROSE, POLLEN][i % 4], trail: [], p: rnd(0, 9) }));
    M.fly = { x: W * 0.75, y: H * 0.3, vx: 0, vy: 0, to: 0, mode: "fly", wait: 0, tongue: 0, f: 0, s: wide ? 0.95 : 0.68, dir: 1 };
    M.mouse = { x: -90, dir: 1, mode: "run", wait: rnd(1, 3), s: wide ? 0.86 : 0.62, sniff: 0 };
    if (still()) { M.fly.x = W * (wide ? 0.9 : 0.86); M.fly.y = H * 0.24; M.mouse.x = W * (wide ? 0.72 : 0.55); M.mouse.wait = 0; for (let i = 0; i < 90; i++) puffs(0.12); }
  }
  // Odour: puffs carried by a wind that wavers, growing and fading as they mix with clean air.
  const wind = (x, y, t) => [16 + 9 * Math.sin(t * 0.31 + y * 0.004), -21 + 7 * Math.sin(t * 0.5 + x * 0.006) + 5 * Math.sin(t * 1.1 + y * 0.013)];
  function puffs(dt) {
    for (const f of M.flowers) {
      f.next -= dt;
      if (f.next <= 0 && M.puffs.length < 120) { f.next = Math.random() < 0.18 ? rnd(0.8, 1.7) : rnd(0.16, 0.34); M.puffs.push({ x: f.x + rnd(-6, 6), y: f.y - 14 * f.s, r: rnd(3, 6) * f.s, age: 0, life: rnd(8, 13), col: f.col, k: rnd(-1, 1), side: f.x > M.w / 2 ? -1 : 1 }); }
    }
    for (const p of M.puffs) {
      const [u, v] = wind(p.x, p.y, M.t);
      p.x += (u * p.side + 11 * Math.sin(M.t * 0.9 + p.k * 5 + p.y * 0.02)) * dt; p.y += v * dt * 1.35; p.r += dt * 2.3; p.age += dt;
    }
    M.puffs = M.puffs.filter((p) => p.age < p.life && p.y > -60);
  }
  function drawPuff(g, p, calm, d) {
    const u = p.age / p.life, a = Math.min(1, p.age * 1.6) * (1 - u) * calm;
    g.globalAlpha = a * (d ? 0.2 : 0.26); oval(g, p.x, p.y, p.r * 1.25, p.r, p.k, p.col);
    g.globalAlpha = a * 0.62; g.lineWidth = 2.2; g.strokeStyle = p.col; g.beginPath();                      // a curl of scent
    for (let q = 0; q <= 14; q++) { const w = p.k * 3 + q * 0.42, r = p.r * (0.92 - q * 0.05); g[q ? "lineTo" : "moveTo"](p.x + Math.cos(w) * r, p.y + Math.sin(w) * r * 0.8); }
    g.stroke();
  }
  function drawFlower(g, f, calm) {
    const sway = Math.sin(M.t * 0.8 + f.p) * 5;
    g.save(); g.globalAlpha = calm; g.translate(f.x, M.h + 6); g.lineCap = "round";
    const top = f.y - M.h;
    for (const [w, c] of [[8 * f.s + 4, INK], [8 * f.s, "#2f9a63"]]) { g.lineWidth = w; g.strokeStyle = c; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(-8, top * 0.5, sway, top); g.stroke(); }
    g.save(); g.translate(-2, top * 0.42); for (const q of [-1, 1]) { g.save(); g.rotate(q * 0.9 + sway * 0.01); oval(g, 0, -19 * f.s, 7.5 * f.s, 20 * f.s, 0, "#4cc07e", 3); g.restore(); } g.restore();
    g.translate(sway, top); g.rotate(sway * 0.012); g.scale(f.s, f.s);
    for (let k = 0; k < 8; k++) { g.save(); g.rotate((k * TAU) / 8); oval(g, 0, -19, 9.5, 15, 0, f.col, 3.4); g.restore(); }
    oval(g, 0, 0, 11, 11, 0, "#6b3b12", 3.4); for (let k = 0; k < 6; k++) oval(g, 5 * Math.cos(k), 5 * Math.sin(k * 1.4), 1.6, 1.6, 0, POLLEN);
    g.restore();
  }
  // A plain tiger (Danaus chrysippus): tawny wings, dark tips with white spots.
  function drawFly(g, b, calm) {
    const flap = b.mode === "sip" ? 0.72 + 0.2 * Math.sin(b.f * 1.6) : 0.28 + 0.72 * Math.abs(Math.sin(b.f * 9));
    g.save(); g.globalAlpha = calm; g.translate(b.x, b.y); g.scale(b.s * b.dir, b.s); g.rotate(b.mode === "sip" ? 0.35 : -0.25 + clamp(b.vy * 0.003, -0.4, 0.4)); g.lineJoin = g.lineCap = "round";
    const wing = (k) => {
      g.save(); g.scale(1, 1); g.transform(flap * k, 0, 0.12 * k, 1, 0, 0);
      pen(g, "M3 2C22 -4 40 12 33 27C27 39 8 33 2 10Z", "#ffa04a", 3.4);
      pen(g, "M2 0C8 -26 34 -50 52 -43C62 -38 47 -8 3 3Z", TIGER, 3.4);
      pen(g, "M33 -44C44 -50 58 -46 55 -34C51 -23 43 -15 36 -11C42 -22 42 -34 33 -44Z", "#3a1c10");
      for (const [x, y, r] of [[45, -38, 2.9], [48, -30, 2.3], [43, -25, 2]]) oval(g, x, y, r, r, 0, "#fff");
      for (const [x, y] of [[16, 11], [23, 16], [14, 20]]) oval(g, x, y, 1.9, 1.9, 0, "#3a1c10");
      g.restore();
    };
    wing(-1); wing(1);
    oval(g, 0, 4, 3.6, 15, 0, "#3a1c10", 2); oval(g, 0, -13, 4.4, 4.4, 0, "#3a1c10", 2); for (const q of [-1.6, 1.6]) oval(g, q, -14, 1, 1, 0, "#fff");
    g.lineWidth = 2; g.strokeStyle = "#3a1c10"; for (const q of [-1, 1]) { g.beginPath(); g.moveTo(q * 1.5, -16); g.quadraticCurveTo(q * 5, -25, q * 9, -28); g.stroke(); oval(g, q * 9.4, -28.6, 1.7, 1.7, 0, "#3a1c10"); }
    g.lineWidth = 2.2; g.beginPath();                                                                           // the proboscis: a coil that straightens
    const n = 26, T = b.tongue; let x = 0, y = -10, a = 1.2;
    g.moveTo(x, y); for (let k = 0; k < n; k++) { const curl = (1 - T) * (0.24 + k * 0.022); a += curl; const st = 0.75 + T * 0.5; x += Math.cos(a + T * 0.35) * st; y += Math.sin(a + T * 0.35) * st; g.lineTo(x, y); }
    g.stroke(); g.restore();
  }
  function moveFly(b, dt) {
    b.f += dt;
    const f = M.flowers[b.to % M.flowers.length];
    if (!f) return;
    const tx = f.x + Math.sin(M.t * 0.8 + f.p) * 5, ty = f.y - 24 * f.s - 8 * b.s;
    if (b.mode === "sip") {
      b.x = tx; b.y = ty + Math.sin(M.t * 2) * 0.8; b.wait -= dt; b.tongue = clamp(b.tongue + dt * (b.wait > 0.9 ? 1.3 : -1.6), 0, 1);
      if (b.wait <= 0) { b.mode = "fly"; b.vy = -120; b.detour = 1; b.to = (b.to + 1 + ((Math.random() * (M.flowers.length - 1)) | 0)) % M.flowers.length; }
      return;
    }
    b.detour = Math.max(0, (b.detour || 0) - dt * 0.22);
    const gx = tx * (1 - b.detour) + b.detour * M.w * 0.5, gy = ty * (1 - b.detour) + b.detour * M.h * 0.2, dx = gx - b.x, dy = gy - b.y, r = Math.hypot(dx, dy) || 1, near = Math.hypot(tx - b.x, ty - b.y);
    const zig = Math.min(1, near / 160);
    b.vx += ((dx / r) * 95 - b.vx) * dt * 1.7 + Math.sin(M.t * 5.1) * 170 * dt * zig; b.vy += ((dy / r) * 95 - b.vy) * dt * 1.7 + Math.sin(M.t * 7.3 + 1) * 260 * dt * zig;
    b.x += b.vx * dt; b.y += b.vy * dt; if (Math.abs(b.vx) > 14) b.dir = b.vx > 0 ? 1 : -1;
    if (near < 12 && !b.detour) { b.mode = "sip"; b.wait = rnd(4, 6.5); b.vx = b.vy = 0; }
  }
  // The mouse: runs, stops, lifts its nose and sniffs. While it sniffs, nearby scent drifts towards it.
  function drawMouse(g, m, calm) {
    const run = m.mode === "run", s = m.s, bob = run ? Math.abs(Math.sin(m.x * 0.11)) * 5 : 0, up = m.mode === "sniff" ? 1 : 0, tw = Math.sin(M.t * 26) * up;
    g.save(); g.globalAlpha = calm; g.translate(m.x, M.h - 8 - bob); g.scale(s * m.dir, s); g.lineCap = g.lineJoin = "round";
    for (const [w, c] of [[9, INK], [4.4, "#ffb3b8"]]) { g.lineWidth = w; g.strokeStyle = c; g.beginPath(); g.moveTo(-34, -14); g.bezierCurveTo(-64, -8, -70, -34 - 7 * Math.sin(M.t * 3), -96, -22 + 7 * Math.sin(M.t * 2.2)); g.stroke(); }
    const leg = (x, p) => { const k = run ? Math.sin(m.x * 0.16 + p) * 9 : 0; oval(g, x + k, -3, 8, 4.6, 0, "#ffc9cc", 3); };
    leg(-20, 0); leg(17, 2.4);
    pen(g, "M-40 -12C-42 -40 -12 -52 14 -44C30 -38 34 -18 26 -7C10 -1 -30 0 -40 -12Z", "#fffaf0", 4);
    leg(-27, 3.1); leg(24, 5.4);
    g.save(); g.translate(20, -31); g.rotate(-0.42 * up + tw * 0.03);
    oval(g, -4, -20, 11, 12, -0.3, "#fffaf0", 4); oval(g, -4, -19, 6, 7, -0.3, "#ffb3b8");
    pen(g, "M-12 4C-14 -15 6 -22 21 -11C31 -4 39 1 41 5C40 12 22 17 5 15C-5 14 -11 11 -12 4Z", "#fffaf0", 4);
    oval(g, 9, -17, 9, 10.5, 0.2, "#fffaf0", 3.6); oval(g, 9, -16, 4.8, 6, 0.2, "#ffb3b8");
    oval(g, 19, -3, 3.3, 3.8, 0, INK); oval(g, 20.2, -4.4, 1.2, 1.2, 0, "#fff"); oval(g, 41 + tw, 4.4, 4, 3.4, 0, ROSE, 2.4);
    g.lineWidth = 1.5; g.strokeStyle = dark() ? "#fff7e4" : INK; for (const q of [-0.5, 0, 0.5]) { g.beginPath(); g.moveTo(33, 7); g.quadraticCurveTo(41, 10 + q * 9, 50, 9 + q * 19 + tw * 2.4); g.stroke(); }
    g.restore(); g.restore();
  }
  function moveMouse(m, dt) {
    if (m.mode === "wait") { m.wait -= dt; if (m.wait <= 0) { m.mode = "run"; m.dir = Math.random() < 0.5 ? 1 : -1; m.x = m.dir > 0 ? -90 : M.w + 90; m.stop = rnd(0.25, 0.75) * M.w; } return; }
    if (m.mode === "sniff") {
      m.wait -= dt; const nx = m.x + 55 * m.s * m.dir, ny = M.h - 55 * m.s;
      for (const p of M.puffs) { const dx = nx - p.x, dy = ny - p.y, r = Math.hypot(dx, dy); if (r < 260) { p.x += (dx / r) * 46 * dt; p.y += (dy / r) * 46 * dt; } }
      if (m.wait <= 0) { m.mode = "run"; m.stop = null; } return;
    }
    if (m.stop === undefined) m.stop = rnd(0.25, 0.7) * M.w;
    m.x += m.dir * 118 * dt;
    if (m.stop !== null && (m.x - m.stop) * m.dir > 0) { m.mode = "sniff"; m.wait = rnd(2.6, 4.6); }
    if (m.x < -110 || m.x > M.w + 110) { m.mode = "wait"; m.wait = rnd(5, 12); }
  }
  // Crawling cells: direction drifts slowly, so each path is a persistent random walk around its home.
  function cell(g, c, dt, calm, d) {
    c.a += gauss() * 0.75 * Math.sqrt(dt || 0); const back = Math.atan2(c.hy - c.y, c.hx - c.x), far = Math.hypot(c.hx - c.x, c.hy - c.y);
    if (far > 60) c.a += Math.sin(back - c.a) * dt * 1.2;
    c.x += Math.cos(c.a) * c.v * dt; c.y += Math.sin(c.a) * c.v * dt; c.p += dt;
    const L = c.trail[c.trail.length - 1]; if (!L || Math.hypot(L[0] - c.x, L[1] - c.y) > 5) c.trail.push([c.x, c.y]); if (c.trail.length > 34) c.trail.shift();
    c.trail.forEach(([x, y], i) => { g.globalAlpha = (calm * 0.45 * i) / 34; oval(g, x, y, 2, 2, 0, c.col); });
    g.globalAlpha = calm * (d ? 0.72 : 0.85); g.beginPath();
    for (let k = 0; k <= 36; k++) { const th = (k * TAU) / 36, f = Math.max(0, Math.cos(th)), q = c.r * (0.86 + 0.42 * f * f + 0.07 * Math.sin(3 * th + c.p * 1.7) + 0.05 * f * Math.sin(9 * th - c.p * 5) - 0.12 * Math.max(0, -Math.cos(th))); g[k ? "lineTo" : "moveTo"](c.x + Math.cos(th + c.a) * q, c.y + Math.sin(th + c.a) * q); }
    g.closePath(); g.fillStyle = c.col; g.fill(); g.lineWidth = 3.4; g.strokeStyle = INK; g.stroke();
    const nx = c.x - Math.cos(c.a) * c.r * 0.22, ny = c.y - Math.sin(c.a) * c.r * 0.22; oval(g, nx, ny, c.r * 0.33, c.r * 0.29, c.a, d ? "#0f4650" : "#fffdf6", 2.4);
  }
  function drawMeadow(dt) {
    const g = ctxOf($("#meadow")), W = M.w, H = M.h;
    if (!g || !W) return;
    const d = dark(), calm = (W > 860 ? 1 : 0.8) * Math.max(0.42, 1 - Math.max(0, scrollY - H * 0.35) / (H * 0.7));          // quieter behind the lists
    M.t += dt; g.clearRect(0, 0, W, H); g.lineCap = g.lineJoin = "round";
    for (const s of M.dust) { g.globalAlpha = (d ? 0.75 : 0.35) * (0.4 + 0.6 * Math.sin(M.t * 1.3 + s.p)) * calm; if (g.globalAlpha > 0.05) oval(g, s.x + Math.sin(M.t * 0.4 + s.p) * 9, s.y, s.r, s.r, 0, d ? POLLEN : "#2f7a55"); }
    for (const c of M.cells) cell(g, c, dt, calm, d);
    puffs(dt); for (const p of M.puffs) drawPuff(g, p, calm, d);
    if (dt && !still()) { moveMouse(M.mouse, dt); moveFly(M.fly, dt); }
    if (M.mouse.mode !== "wait") drawMouse(g, M.mouse, calm);
    for (const f of M.flowers) drawFlower(g, f, calm);
    drawFly(g, M.fly, calm); g.globalAlpha = 1;
  }
  function scent(x, y, n) { if (still() || M.puffs.length > 150) return; for (let i = 0; i < n; i++) M.puffs.push({ x: x + rnd(-14, 14), y: y + rnd(-14, 14), r: rnd(4, 11), age: 0, life: rnd(2.5, 5), col: [TIGER, POLLEN, ROSE, AIR, LEAF][i % 5], k: rnd(-1, 1), side: i % 2 ? 1 : -1 }); }

  // ── the avatar: tap for a one-liner, goggles included ────────────────────
  const QUIPS = ["Sniff first. Panic later.", "I have a nose for deadlines.", "Train the mouse. Trust the mouse. Thank the mouse.", "Follow the plume. It goes somewhere good.", "Lick, breathe, repeat. That’s the data.", "Random walk, persistent direction.",
    "Butterflies unroll a tongue. I unroll a CV.", "Breathing trace: filtered. Nerves: mostly.", "Smells like an offer letter.", "High-speed camera, slow coffee.", "n = 1 of me. Highly significant.", "Good things come to those who e-mail the lab."];
  let quip = -1;
  function sayNext() { const el = $("#quip"); if (!el) return; quip = quip < 0 ? new Date().getDate() % QUIPS.length : (quip + 1) % QUIPS.length; el.textContent = QUIPS[quip]; el.classList.remove("pop"); void el.offsetWidth; el.classList.add("pop"); }
  function avatar() {
    const b = $("#portrait");
    sayNext();
    if (!b) return;
    // the drawing goes inline so its goggles can be dropped by a tap; without a connection the plain picture stays
    try { fetch("sumit.svg").then((r) => r.text()).then((x) => { if (/^<svg /.test(x)) b.innerHTML = x; }).catch(() => {}); } catch (e) { /* the picture stays */ }
    let off;
    b.addEventListener("click", () => {
      const svg = b.querySelector("svg"), r = b.getBoundingClientRect();
      if (svg) { svg.classList.add("cool"); clearTimeout(off); off = setTimeout(() => svg.classList.remove("cool"), 2600); }
      sayNext(); B.kick = 1; scent(r.left + r.width / 2, r.top + r.height / 2, 14);
    });
  }

  // ── the pretend olfactory bulb around the portrait ───────────────────────
  const NG = 30, B = { t: 0, phase: 0, sniffs: 0, spikes: 0, g: [], odour: 0, sp: [], kick: 0 };
  const COLS = [TIGER, POLLEN, LEAF, AIR, ROSE];
  function newOdour() { B.odour++; B.g.forEach((q) => { q.k = Math.random() < 0.36 ? rnd(0.45, 1) : rnd(0, 0.12); q.at = rnd(0.02, 0.4); }); }
  function buildRing() { B.g = Array.from({ length: NG }, (_, i) => ({ a: (i * TAU) / NG + rnd(-0.03, 0.03), r: 0.875 + (i % 2 ? 0.045 : -0.03) + rnd(-0.012, 0.012), s: rnd(0.034, 0.05), v: 0, col: COLS[i % 5], k: 0, at: 0 })); newOdour(); }
  function stepRing(dt) {
    B.t += dt; const was = B.phase; B.kick = Math.max(0, B.kick - dt * 0.35); B.phase = (B.phase + dt * (B.kick ? 2.2 : 0.62)) % 1;
    if (B.phase < was) { B.sniffs++; if (B.sniffs % 4 === 0) newOdour(); }
    for (const q of B.g) {
      const on = B.phase > q.at && B.phase < q.at + 0.32 ? q.k : 0; q.v += (on - q.v) * Math.min(1, dt * 9);
      if (Math.random() < (on * 13 + 0.25) * dt) { B.spikes++; if (B.sp.length < 90) B.sp.push({ a: q.a, r: q.r, col: q.col }); }
    }
    for (const s of B.sp) s.r -= dt * 0.42; B.sp = B.sp.filter((s) => s.r > 0.6);
  }
  function drawRing() {
    const c = $("#ring"), g = ctxOf(c);
    if (!g) return;
    const R = c.width / 2, d = dark();
    g.clearRect(0, 0, c.width, c.height); g.save(); g.translate(R, R); g.lineCap = "round";
    g.beginPath(); for (let k = 0; k <= 180; k++) { const th = (k * TAU) / 180, u = (((k / 180) * 3 - B.phase) % 1 + 1) % 1, q = R * (0.725 + 0.021 * Math.sin(u * TAU)); g[k ? "lineTo" : "moveTo"](Math.cos(th) * q, Math.sin(th) * q); }
    g.strokeStyle = d ? "rgba(143,214,255,.75)" : "rgba(15,97,128,.6)"; g.lineWidth = 5; g.stroke();                               // breathing, wrapped into a ring
    for (const q of B.g) {
      const x = Math.cos(q.a), y = Math.sin(q.a);
      g.globalAlpha = 0.28 + 0.6 * q.v; g.strokeStyle = q.col; g.lineWidth = 3 + 3 * q.v; g.beginPath(); g.moveTo(x * R * 0.77, y * R * 0.77); g.lineTo(x * R * (q.r - q.s), y * R * (q.r - q.s)); g.stroke();
      if (q.v > 0.05) { g.globalAlpha = q.v * 0.35; oval(g, x * R * q.r, y * R * q.r, R * q.s * 1.75, R * q.s * 1.75, 0, q.col); }
      g.globalAlpha = 1; oval(g, x * R * q.r, y * R * q.r, R * q.s, R * q.s, 0, d ? "#1d5059" : "#dfeadb", 5); g.globalAlpha = 0.16 + 0.84 * q.v; oval(g, x * R * q.r, y * R * q.r, R * q.s * 0.8, R * q.s * 0.8, 0, q.col); g.globalAlpha = 1;
    }
    for (const s of B.sp) { g.globalAlpha = clamp((s.r - 0.6) * 6, 0, 1); oval(g, Math.cos(s.a) * R * s.r, Math.sin(s.a) * R * s.r, 7, 7, 0, d ? "#fff7e4" : INK); }
    g.restore(); g.globalAlpha = 1;
  }
  const countText = () => { const el = $("#counts"); if (el) el.textContent = `${B.sniffs} sniffs, ${B.spikes.toLocaleString("en-GB")} simulated spikes`; };

  // ── the bench: odour, air pressure, or both? ─────────────────────────────
  // rate(t) = softplus-like drive, divided by 1 + total drive, so both together give less than the sum (a common finding for combined senses).
  // Eight cells lean to odour (late in the breath), eight to pressure (early in the breath). A toy, with made-up numbers.
  const K = { n: 16, dur: 2, breath: 3, seed: 7 };
  const cellsOf = () => Array.from({ length: K.n }, (_, i) => { const o = i / (K.n - 1); return { o: 1.15 - o, a: 0.15 + o, base: 2.5, po: 0.42 + 0.05 * Math.sin(i * 2.1), pa: 0.16 + 0.04 * Math.cos(i * 1.7) }; });
  const bump = (ph, at, w) => { let d = Math.abs(ph - at); d = Math.min(d, 1 - d); return Math.exp(-(d * d) / (2 * w * w)); };
  const rate = (c, ph, O, A) => { const x = c.o * O * bump(ph, c.po, 0.13), y = c.a * A * bump(ph, c.pa, 0.1); return c.base + (95 * (x + y)) / (1 + 0.75 * (c.o * O + c.a * A)); };
  function mulberry(a) { return () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function simulate(O, A, breath, dur, seed) {
    const cs = cellsOf(), rand = mulberry(seed), dt = 0.001, out = [];
    for (const c of cs) { const s = []; let last = -1; for (let t = 0; t < dur; t += dt) if (t - last > 0.004 && rand() < rate(c, (t * breath) % 1, O, A) * dt) { s.push(t); last = t; } out.push(s); }
    return out;
  }
  // how tightly spikes sit at one point of the breath: 0 none, 1 perfect (vector strength)
  function locking(sp, breath) { let x = 0, y = 0, n = 0; for (const s of sp) for (const t of s) { const p = ((t * breath) % 1) * TAU; x += Math.cos(p); y += Math.sin(p); n++; } return n ? Math.hypot(x, y) / n : 0; }
  function inputs() { const v = (id, d) => +(($(id) || {}).value || d) / 100, m = $("#mech"); return { O: v("#odour", 60), A: v("#air", 45), on: !m || m.checked }; }
  function bench() {
    const { O, A, on } = inputs(), A2 = on ? A : 0, sp = simulate(O, A2, K.breath, K.dur, K.seed), n = sp.reduce((a, s) => a + s.length, 0), long = simulate(O, A2, K.breath, 20, 11);
    K.last = { O, A: A2, sp, n, rate: long.reduce((a, s) => a + s.length, 0) / 20 / K.n, lock: locking(long, K.breath) };
    const o = $("#odourout"), a = $("#airout"), word = (v) => (v < 0.03 ? "none" : v < 0.35 ? "faint" : v < 0.7 ? "clear" : "strong");
    if (o) o.textContent = word(O); if (a) a.textContent = word(A);
    const vd = $("#verdict");
    if (vd) {
      const r = Math.round(K.last.rate), so = O > 0.12, sa = A2 > 0.12;
      vd.textContent = (so && sa ? "Both arrive. Air speaks first in each inhale, then odour, and together they give less than the sum of the two." : so ? (A > 0.12 && !on ? "The air still pushes, but no neuron feels it. Only the odour is left, late in each inhale." : "Odour alone. Spikes gather late in each inhale.")
        : sa ? "Clean air, and the neurons still fire. They follow the breath itself, not a smell." : "Almost nothing to report. What is left is background firing with no rhythm.") + ` About ${r} spike${r === 1 ? "" : "s"} per second in each neuron.`;
      vd.dataset.state = so && sa ? "good" : so || sa ? "edge" : "bad";
    }
    drawBench();
  }
  function drawBench() {
    const c = $("#spikes"), g = ctxOf(c);
    if (!g || !K.last) return;
    const dpr = Math.min(2, window.devicePixelRatio || 1), W = c.clientWidth || 640, H = c.clientHeight || 340;
    c.width = W * dpr; c.height = H * dpr; g.setTransform(dpr, 0, 0, dpr, 0, 0);
    const css = getComputedStyle(document.documentElement), v = (n, d) => (css.getPropertyValue(n) || d).trim(), mut = v("--muted", "#888"), air = v("--air", "#8bf"), od = v("--tiger", "#f84"), ink = v("--ink-2", "#ccc");
    const L = 60, R = 12, T = 12, br = 54, bot = 38, pw = W - L - R, x = (t) => L + (t / K.dur) * pw, y0 = T + br + 14, rh = (H - y0 - bot) / K.n;
    g.clearRect(0, 0, W, H); g.font = "12px Figtree, system-ui, sans-serif"; g.lineCap = "round";
    g.globalAlpha = 0.13; g.fillStyle = air; for (let k = 0; k < K.dur * K.breath; k++) g.fillRect(x(k / K.breath), T, (0.5 / K.breath / K.dur) * pw, H - bot - T);       // breathing in
    g.globalAlpha = 1; g.strokeStyle = air; g.lineWidth = 2.4; g.beginPath(); for (let q = 0; q <= 400; q++) { const t = (q / 400) * K.dur; g[q ? "lineTo" : "moveTo"](x(t), T + br / 2 - Math.sin(t * K.breath * TAU) * br * 0.4); } g.stroke();
    K.last.sp.forEach((s, i) => { const k = i / (K.n - 1); g.strokeStyle = k < 0.5 ? od : air; g.lineWidth = Math.max(1.6, Math.min(2.6, rh * 0.22)); g.beginPath(); for (const t of s) { g.moveTo(x(t), y0 + i * rh + rh * 0.14); g.lineTo(x(t), y0 + i * rh + rh * 0.86); } g.stroke(); });
    g.fillStyle = mut; g.textAlign = "right"; g.textBaseline = "middle"; g.fillText("Breath", L - 9, T + br / 2);
    g.fillStyle = od; g.fillText("Odour", L - 9, y0 + rh * 3.6); g.fillText("cells", L - 9, y0 + rh * 3.6 + 14); g.fillStyle = air; g.fillText("Air", L - 9, y0 + rh * 11.6); g.fillText("cells", L - 9, y0 + rh * 11.6 + 14);
    g.fillStyle = mut; g.textAlign = "center"; g.textBaseline = "alphabetic"; for (let t = 0; t <= K.dur + 1e-6; t += 0.5) g.fillText(String(t), clamp(x(t), L + 3, W - R - 6), H - bot + 17);
    g.fillText("Time (s). Shaded: breathing in", L + pw / 2, H - 4); void ink;
  }

  // ── a puff of pollen when something is saved ─────────────────────────────
  function burst() {
    const c = $("#burst"), g = ctxOf(c);
    if (!g || still()) return;
    const W = (c.width = innerWidth), H = (c.height = innerHeight), bits = Array.from({ length: 70 }, () => { const a = Math.random() * TAU, q = rnd(3, 12); return { x: W / 2, y: H * 0.4, vx: Math.cos(a) * q, vy: Math.sin(a) * q, c: COLS[(Math.random() * 5) | 0], s: rnd(3, 7), a }; });
    let t = 0;
    (function step() {
      g.clearRect(0, 0, W, H); g.globalAlpha = Math.max(0, 1 - t / 48);
      for (const b of bits) { b.x += b.vx; b.y += b.vy; b.vx *= 0.97; b.vy *= 0.97; oval(g, b.x, b.y, b.s, b.s * 0.6, b.a + t * 0.1, b.c); }
      if (++t < 50) requestAnimationFrame(step); else g.clearRect(0, 0, W, H);
    })();
  }

  // ── run ──────────────────────────────────────────────────────────────────
  let lastT = 0, frame = 0;
  function loop(t) {
    requestAnimationFrame(loop);
    if (document.hidden || t - lastT < 32) return;                                                              // about 30 frames a second
    const dt = Math.min(0.08, (t - lastT) / 1000); lastT = t; frame++;
    drawMeadow(dt);
    if (scrollY < innerHeight * 1.4) { stepRing(dt); drawRing(); if (frame % 12 === 0) countText(); }
  }
  function init() {
    buildRing(); for (let i = 0; i < 70; i++) stepRing(0.05);
    avatar(); build(); drawMeadow(0); drawRing(); countText(); bench();
    const redraw = () => { drawMeadow(0); drawRing(); drawBench(); };
    for (const id of ["#odour", "#air", "#mech"]) if ($(id)) $(id).addEventListener("input", bench);
    document.querySelectorAll("[data-breath]").forEach((b) => b.addEventListener("click", () => { K.breath = +b.dataset.breath; document.querySelectorAll("[data-breath]").forEach((o) => o.setAttribute("aria-pressed", String(o === b))); bench(); }));
    const hero = $(".hero");
    if (hero) hero.addEventListener("pointerdown", (e) => { if (!e.target.closest("button, a")) scent(e.clientX, e.clientY, 7); });                 // tap the meadow, get scent
    let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { if (Math.abs(innerWidth - M.w) > 40 || innerHeight - M.h > 120) build(); redraw(); }, 200); });
    if (typeof MutationObserver !== "undefined") new MutationObserver(redraw).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(drawBench);
    if (!still() && ctxOf($("#meadow"))) requestAnimationFrame(loop);
  }
  window.Scene = { burst, bench, simulate, locking, state: { M, B, K } };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
