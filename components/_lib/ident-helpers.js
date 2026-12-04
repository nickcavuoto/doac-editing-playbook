/* Helpers shared by the ident / card family: name-ident-card, letterbox-bars, lower-third-news, sponsor-progress-bar,
   end-card, brand-ident-card, bumper-2022. Loaded AFTER doac.js. Pure functions of time; no timers.
   Units: every px value in these components is written for a 720p frame and scaled by u = frame height / 720. */
(function () {
  const D = window.DOAC;
  const I = {};

  /* Load the font faces a component needs BEFORE measuring text (headless render waits for the promise). */
  I.load = specs => Promise.all(specs.map(s => document.fonts.load(s, 'AaBbHh0123 ')));

  /* Cap height of a font as a fraction of its font-size, measured with canvas (so caps can be sized in % of frame height). */
  const capCache = {};
  I.capRatio = (family, weight, style) => {
    const k = family + '|' + weight + '|' + (style || '');
    if (capCache[k]) return capCache[k];
    const c = document.createElement('canvas').getContext('2d');
    c.font = (style || 'normal') + ' ' + weight + ' 200px ' + family;
    const m = c.measureText('H');
    return (capCache[k] = (m.actualBoundingBoxAscent || 145) / 200);
  };

  /* Piecewise-linear lookup. keys = [[x0,y0],[x1,y1],...] with ascending x. */
  I.lerpKeys = (keys, x) => {
    if (x <= keys[0][0]) return keys[0][1];
    for (let i = 1; i < keys.length; i++) {
      if (x <= keys[i][0]) { const a = keys[i - 1], b = keys[i]; return a[1] + (b[1] - a[1]) * (x - a[0]) / Math.max(b[0] - a[0], 1e-9); }
    }
    return keys[keys.length - 1][1];
  };

  /* Shrink an element's font-size (letter-spacing is in em so it scales too) until it is no wider than maxW px. */
  I.fit = (e, maxW) => {
    for (let i = 0; i < 4; i++) {
      const w = e.getBoundingClientRect().width;
      if (w <= maxW + 0.5) break;
      e.style.fontSize = (parseFloat(e.style.fontSize) * maxW / w) + 'px';
    }
    return e;
  };

  /* Hard extruded shadow: n 1px steps down-right in one colour (R-GFX-10 "hard extruded dark shadow"). */
  I.extrude = (colour, depth, dx, dy) => {
    const out = []; const n = Math.max(1, Math.round(depth));
    for (let i = 1; i <= n; i++) out.push((dx * i) + 'px ' + (dy * i) + 'px 0 ' + colour);
    return out.join(',');
  };

  /* White-flash alpha at time T for flashes starting at the listed times: full for `hold` s, then a squared decay over `decay` s
     (R-GFX-33: 0.04-0.16 s flash, 0.6 s decay for a name flash). */
  I.flash = (T, times, o) => {
    o = Object.assign({ hold: 0.08, decay: 0.6, peak: 0.86 }, o || {});
    let v = 0;
    times.forEach(f => {
      const a = T - f; if (a < 0) return;
      const x = a < o.hold ? o.peak : o.peak * Math.pow(1 - D.clamp((a - o.hold) / o.decay), 2);
      v = Math.max(v, x);
    });
    return v;
  };

  /* Deterministic pseudo-random in [0,1) from an integer (so glitch frames repeat exactly). */
  I.rnd = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };

  /* Directional (horizontal) blur for whips. Returns a function setBlur(px) and the css filter string to use. */
  let mbN = 0;
  I.motionBlur = () => {
    const id = 'mb' + (mbN++);
    const ns = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(ns, 'svg'); svg.setAttribute('width', '0'); svg.setAttribute('height', '0'); svg.style.position = 'absolute';
    svg.innerHTML = '<filter id="' + id + '" x="-30%" y="-5%" width="160%" height="110%"><feGaussianBlur stdDeviation="0 0"/></filter>';
    document.body.appendChild(svg);
    const f = svg.querySelector('feGaussianBlur');
    return { filter: 'url(#' + id + ')', set: px => f.setAttribute('stdDeviation', Math.max(0, px).toFixed(2) + ' 0') };
  };

  /* Head-and-shoulders placeholder (original artwork, never a real person). Appended to `parent`; returns the svg. */
  I.silhouette = (parent, o) => {
    o = Object.assign({ w: 300, h: 400, left: 0, bottom: 0, tint: '#c9a37a', rim: '#ffd9a8', alpha: 1, blur: 0 }, o || {});
    const id = 'sg' + (mbN++);
    const s = D.el('div', 'sil2', parent);
    D.css(s, { position: 'absolute', left: o.left + 'px', bottom: o.bottom + 'px', width: o.w + 'px', height: o.h + 'px', opacity: o.alpha, filter: o.blur ? 'blur(' + o.blur + 'px)' : 'none' });
    s.innerHTML = '<svg viewBox="0 0 200 260" width="100%" height="100%" preserveAspectRatio="xMidYMax meet"><defs>' +
      '<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="' + o.rim + '"/><stop offset="0.28" stop-color="' + o.tint + '"/><stop offset="1" stop-color="#17120d"/></linearGradient></defs>' +
      '<g fill="url(#' + id + ')"><ellipse cx="100" cy="84" rx="40" ry="50"/><path d="M14 262 C22 180 60 148 100 148 C140 148 178 180 186 262 Z"/></g></svg>';
    return s;
  };

  /* Draw through live(): it clears the overlay and redraws if the window is resized (useful when you open template.html in a browser and drag the window).
     It is NOT a render workaround: components/_lib/render.py loads every template in an iframe of exactly the frame size, so no resize ever happens there
     and innerWidth/innerHeight are already the true frame size on first draw. */
  I.live = fn => {
    const go = () => { document.querySelectorAll('body > :not(script):not(#plate)').forEach(e => e.remove()); fn(); };
    go(); window.addEventListener('resize', go);
  };

  window.IDENT = I;
})();
