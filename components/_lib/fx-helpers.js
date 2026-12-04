/* Helpers for the transition / effect overlays: flash-cut, light-leak-flash, archive-window, glitch-rewind, strobe-pulse,
   split-screen-seam, neon-icon-overlay. Loaded AFTER doac.js and ident-helpers.js. Pure functions of time; no timers.
   Units: px values are written for a 720p frame and scaled by u = frame height / 720. Everything here is original artwork.   */
(function () {
  const D = window.DOAC, I = window.IDENT;
  const F = {};

  /* Frame index and frame-snapped time at the render's fps (?fps= in the URL, default 25). Effects that step per frame use these so they repeat exactly. */
  F.fi = T => Math.floor(T * D.FPS + 1e-6);
  F.snap = T => F.fi(T) / D.FPS;

  /* Film grain / noise as an SVG feTurbulence tile, white specks with random alpha. seed changes per frame (pass F.fi(T)). */
  F.grainURL = (seed, freq, size) => 'url("data:image/svg+xml;utf8,' + encodeURIComponent(
    "<svg xmlns='http://www.w3.org/2000/svg' width='" + size + "' height='" + size + "'><filter id='n' x='0' y='0' width='100%' height='100%'>" +
    "<feTurbulence type='fractalNoise' baseFrequency='" + freq + "' numOctaves='2' seed='" + (seed % 997) + "' stitchTiles='stitch'/>" +
    "<feColorMatrix type='matrix' values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  2.2 0 0 0 -0.95'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>") + '")';
  F.grain = (parent, T, o) => {
    o = Object.assign({ opacity: 0.35, size: 256, freq: 0.8, rect: null, blend: 'normal' }, o || {});
    const r = o.rect || { x: 0, y: 0, w: D.W(), h: D.H() };
    const k = F.fi(T);
    return D.css(D.el('div', 'grain', parent), { position: 'absolute', left: r.x + 'px', top: r.y + 'px', width: r.w + 'px', height: r.h + 'px', opacity: o.opacity, mixBlendMode: o.blend,
      backgroundImage: F.grainURL(k * 7 + 3, o.freq, o.size), backgroundSize: o.size + 'px ' + o.size + 'px', backgroundPosition: Math.round(I.rnd(k + 1) * o.size) + 'px ' + Math.round(I.rnd(k + 2) * o.size) + 'px', pointerEvents: 'none' });
  };

  /* Dust, hairs and scratches inside rect {x,y,w,h}. A new pattern every `hold` frames (film runs 1-3 frames per pattern). */
  F.dust = (parent, T, o) => {
    o = Object.assign({ n: 46, hold: 2, u: 1, seed: 0, hairs: 4, scratches: 3, rect: { x: 0, y: 0, w: D.W(), h: D.H() }, dark: 0.35 }, o || {});
    const r = o.rect, k = Math.floor(F.fi(T) / o.hold) + o.seed, u = o.u, R = n => I.rnd(k * 101 + n);
    const svg = [];
    for (let i = 0; i < o.n; i++) {
      const x = R(i * 3 + 1) * r.w, y = R(i * 3 + 2) * r.h, s = (0.5 + R(i * 3 + 3) * R(i * 3 + 3) * 3.2) * u, dark = R(i + 900) < o.dark;
      svg.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + s.toFixed(2) + '" fill="' + (dark ? 'rgba(10,8,6,0.85)' : 'rgba(255,248,235,0.8)') + '"/>');
    }
    for (let i = 0; i < o.hairs; i++) {                                    // short curved hairs
      const x = R(i * 7 + 400) * r.w, y = R(i * 7 + 401) * r.h, L = (14 + R(i * 7 + 402) * 40) * u, a = R(i * 7 + 403) * Math.PI * 2, b = (R(i * 7 + 404) - 0.5) * 22 * u;
      const x2 = x + Math.cos(a) * L, y2 = y + Math.sin(a) * L, cx = (x + x2) / 2 + b, cy = (y + y2) / 2 - b;
      svg.push('<path d="M' + x.toFixed(1) + ' ' + y.toFixed(1) + ' Q' + cx.toFixed(1) + ' ' + cy.toFixed(1) + ' ' + x2.toFixed(1) + ' ' + y2.toFixed(1) + '" fill="none" stroke="rgba(235,225,205,0.55)" stroke-width="' + (0.9 * u).toFixed(2) + '"/>');
    }
    for (let i = 0; i < o.scratches; i++) {                                // vertical scratches
      if (R(i + 700) < 0.45) continue;
      const x = R(i * 5 + 500) * r.w, y0 = R(i * 5 + 501) * r.h * 0.5, y1 = y0 + (0.3 + R(i * 5 + 502) * 0.7) * r.h;
      svg.push('<line x1="' + x.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + (x + (R(i + 600) - 0.5) * 6 * u).toFixed(1) + '" y2="' + y1.toFixed(1) + '" stroke="rgba(255,250,240,' + (0.18 + R(i + 650) * 0.2).toFixed(2) + ')" stroke-width="' + (1.1 * u).toFixed(2) + '"/>');
    }
    const e = D.css(D.el('div', 'dust', parent), { position: 'absolute', left: r.x + 'px', top: r.y + 'px', width: r.w + 'px', height: r.h + 'px', pointerEvents: 'none' });
    e.innerHTML = '<svg width="' + r.w + '" height="' + r.h + '" xmlns="http://www.w3.org/2000/svg">' + svg.join('') + '</svg>';
    return e;
  };

  /* Soft-edged window: four feathered bars of `colour` leave a transparent rectangle rect {x,y,w,h}; the feather is centred on each edge.
     Overlapping gradients make soft rounded corners. */
  F.softBars = (parent, rect, feather, colour) => {
    const W = D.W(), H = D.H(), f = Math.max(1, feather), c = colour, t = 'rgba(0,0,0,0)';
    const mk = (l, t0, w, h, g) => D.css(D.el('div', 'bar', parent), { position: 'absolute', left: l + 'px', top: t0 + 'px', width: Math.max(0, w) + 'px', height: Math.max(0, h) + 'px', background: g });
    const x0 = rect.x, y0 = rect.y, x1 = rect.x + rect.w, y1 = rect.y + rect.h;
    const solid = (edge, dir) => c + ' 0px, ' + c + ' ' + Math.max(0, edge - f / 2) + 'px, ' + t + ' ' + (edge + f / 2) + 'px';
    mk(0, 0, W, y0 + f / 2, 'linear-gradient(to bottom, ' + solid(y0) + ')');
    mk(0, y1 - f / 2, W, H - (y1 - f / 2), 'linear-gradient(to top, ' + c + ' 0px, ' + c + ' ' + Math.max(0, H - y1 - f / 2) + 'px, ' + t + ' ' + (H - y1 + f / 2) + 'px)');
    mk(0, 0, x0 + f / 2, H, 'linear-gradient(to right, ' + solid(x0) + ')');
    mk(x1 - f / 2, 0, W - (x1 - f / 2), H, 'linear-gradient(to left, ' + c + ' 0px, ' + c + ' ' + Math.max(0, W - x1 - f / 2) + 'px, ' + t + ' ' + (W - x1 + f / 2) + 'px)');
  };

  /* RGB-split text: red and cyan copies offset by `split` px behind a white core (R-GFX-41). Returns the wrapper. */
  F.rgbText = (parent, text, o) => {
    o = Object.assign({ x: 0, y: 0, size: 40, family: D.TK.type.mono.stack, weight: 700, split: 4, track: '0.08em', core: '#fff', alpha: 1 }, o || {});
    const w = D.css(D.el('div', 'rgbt', parent), { position: 'absolute', left: o.x + 'px', top: o.y + 'px', opacity: o.alpha, fontFamily: o.family, fontWeight: o.weight, fontSize: o.size + 'px', letterSpacing: o.track, lineHeight: 1, whiteSpace: 'nowrap', transform: o.transform || 'none', transformOrigin: '0 0' });
    const layer = (col, dx, dy, blend) => D.css(D.el('div', 'l', w, text), { position: dx || dy ? 'absolute' : 'relative', left: dx + 'px', top: dy + 'px', color: col, mixBlendMode: blend || 'normal' });
    layer('#ff2a3a', -o.split, 0, 'screen'); layer('#19e6ff', o.split, 0, 'screen'); layer(o.core, 0, 0, 'normal');
    return w;
  };

  window.FX = F;
})();
