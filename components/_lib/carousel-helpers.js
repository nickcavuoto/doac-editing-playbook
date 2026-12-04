/* Carousel slide engine shared by carousel-hook-slide, carousel-quote-slide, carousel-list-slide and carousel-cta-slide.
   Adaptation (craft default), not measured on DOAC: it translates measured caption and thumbnail rules to a still 4:5 slide (1080x1350).
   Loaded AFTER doac.js and stack.js. A slide is a still: T is ignored. Every size is a fraction of the slide height H, so the
   components also render at 1080x1080 or 1080x1920, but the safe margins below are written for 4:5.
   Fonts are open-licence stand-ins (design/tokens.json type classes). No image, no network. */
(function () {
  const D = window.DOAC, TK = D.TK;
  const C = {};

  /* Load the faces before measuring text (canvas and getBoundingClientRect need them). */
  C.load = () => Promise.all(['900 100px Inter', '800 100px Inter', '600 100px Inter', '400 100px Inter', 'italic 600 100px Inter', '400 100px "Instrument Serif"',
    'italic 400 100px "Instrument Serif"', '700 100px Oswald', '400 100px "Archivo Black"'].map(s => document.fonts.load(s, 'AaBbHh0123 ')));

  /* Safe zone (craft default C): 8% each side, 7% top, 12% bottom (the bottom band holds the swipe row and platform UI).
     props.marginFrac / topFrac / bottomFrac override; check.py FAILs a side margin under 0.06. */
  C.geom = p => {
    const W = D.W(), H = D.H();
    const m = p.marginFrac != null ? p.marginFrac : 0.08, top = p.topFrac != null ? p.topFrac : 0.07, bot = p.bottomFrac != null ? p.bottomFrac : 0.12;
    return { W, H, u: H / 720, m, x0: m * W, x1: W - m * W, y0: top * H, y1: H - bot * H, w: W - 2 * m * W, h: H * (1 - top - bot) };
  };

  /* Ground: 'black' = ink_black #050505 (R-PKG-02); 'studio' = dark blue-grey soft-lit room (R-PKG-02 alternative); 'none' = transparent, for compositing over a photo. */
  C.ground = (kind, g) => {
    const root = D.css(D.el('div', 'slide', document.body), { position: 'absolute', left: 0, top: 0, width: g.W + 'px', height: g.H + 'px', overflow: 'hidden' });
    if (kind === 'studio') {
      root.style.background = 'radial-gradient(90% 70% at 50% 38%, #1d2633 0%, #0e131b 55%, #05070a 100%)';
      [[0.22, 0.2, 90, 0.10], [0.74, 0.14, 70, 0.07], [0.84, 0.46, 110, 0.07], [0.12, 0.62, 80, 0.07]].forEach(b => {
        D.css(D.el('div', 'bokeh', root), { position: 'absolute', left: (b[0] * g.W - b[2] * g.u) + 'px', top: (b[1] * g.H - b[2] * g.u) + 'px', width: (2 * b[2] * g.u) + 'px', height: (2 * b[2] * g.u) + 'px', borderRadius: '50%', background: 'rgba(120,150,190,' + b[3] + ')', filter: 'blur(' + (16 * g.u) + 'px)' });
      });
    } else if (kind === 'none') root.style.background = 'transparent';
    else root.style.background = TK.color.ink_black.hex;
    return root;
  };

  /* Soft dark drop shadow for white caption text (R-CAP-30: about 3-4 px at 720p, down-right, no outline), scaled to the slide height. */
  C.shadow = H => TK.shadow.css_720p.replace(/3px 3px 6px/, (H * 0.0042) + 'px ' + (H * 0.0042) + 'px ' + (H * 0.0083) + 'px');

  /* Curly quotation marks (R-CAP-42): straight " and ' become typographic. */
  C.curly = s => String(s)
    .replace(/(^|[\s(\[—-])"/g, '$1“').replace(/"/g, '”')
    .replace(/(^|[\s(\[—-])'/g, '$1‘').replace(/'/g, '’');

  /* Word stack, centred or left, shared with the caption roles of word-stack-caption (stack.js roleStyle): connective, payload,
     reflective, friction, positive, number, money, host, quote. lines = [[{text, role, color?}, ...], ...].
     o = {base (px), scale (payload / connective), mode, maxW, maxH, align, shadow, noGlow}. Shrinks every size by the same factor until it fits maxW x maxH
     (the payload:connective ratio never changes). Returns the box; box.dataset.fit is the shrink factor. */
  C.stack = (parent, lines, o) => {
    const left = o.align === 'left';
    const box = D.css(D.el('div', 'stack', parent), { display: 'flex', flexDirection: 'column', alignItems: left ? 'flex-start' : 'center', textShadow: o.shadow || 'none' });
    let base = o.base;
    const draw = () => {
      box.innerHTML = ''; box.style.gap = (base * 0.3) + 'px';
      lines.forEach(ln => {
        const row = D.css(D.el('div', 'line', box), { display: 'flex', alignItems: 'baseline', justifyContent: left ? 'flex-start' : 'center', gap: (base * 0.28) + 'px', whiteSpace: 'nowrap' });
        ln.forEach(w => {
          const st = DOACStack.roleStyle(w.role || 'connective', o.mode, base, o.scale);
          const s = D.el('span', 'w', row, w.text);
          D.css(s, { fontFamily: st.fontFamily, fontWeight: st.fontWeight, color: st.color, fontSize: st.fontSize, textTransform: st.textTransform, fontStyle: st.fontStyle || 'normal', lineHeight: 1, letterSpacing: st.letterSpacing || '0' });
          if (st.glow && !o.noGlow) s.style.textShadow = '0 0 ' + (base * 0.3) + 'px ' + st.color + ', 0 0 ' + (base * 0.7) + 'px ' + st.color + ', ' + (o.shadow || 'none');
          if (w.color) s.style.color = D.color(w.color);
          if (w.mul) s.style.fontSize = (parseFloat(st.fontSize) * w.mul) + 'px';                 // token size as a multiple of its role size (quotation marks)
          if (w.mark === 'open') s.style.marginRight = (-base * 0.14) + 'px';                      // tuck the curly mark against its word
          if (w.mark === 'close') s.style.marginLeft = (-base * 0.14) + 'px';
        });
      });
    };
    draw();
    for (let i = 0; i < 40; i++) {
      const r = box.getBoundingClientRect();
      if (r.width <= o.maxW + 0.5 && (!o.maxH || r.height <= o.maxH + 0.5)) break;
      base *= 0.95; draw();
    }
    box.dataset.fit = (base / o.base).toFixed(3); box.dataset.base = base.toFixed(1);
    return box;
  };

  /* Swipe row (craft default): one dot per slide, the current slide a long white pill, and "swipe" with an arrow on every slide except the last.
     sw = {index (1-based), total, hint (default true)}. Sits in the bottom safe band, inside the side margins. */
  C.swipe = (root, sw, g) => {
    if (!sw) return null;
    const row = D.css(D.el('div', 'swipe', root), { position: 'absolute', left: g.x0 + 'px', width: g.w + 'px', top: (g.H * 0.938) + 'px', transform: 'translateY(-50%)', display: 'flex', alignItems: 'center', justifyContent: 'space-between' });
    const dots = D.css(D.el('div', 'dots', row), { display: 'flex', alignItems: 'center', gap: (g.H * 0.0095) + 'px' });
    const d = g.H * 0.0105;
    for (let i = 1; i <= sw.total; i++) {
      D.css(D.el('div', 'dot', dots), { height: d + 'px', width: (i === sw.index ? d * 3 : d) + 'px', borderRadius: d + 'px', background: i === sw.index ? '#fff' : 'rgba(255,255,255,0.35)' });
    }
    if (sw.hint !== false && sw.index < sw.total) {
      const hint = D.css(D.el('div', 'hint', row), { display: 'flex', alignItems: 'center', gap: (g.H * 0.012) + 'px', color: 'rgba(255,255,255,0.85)', fontFamily: TK.type.grotesque.stack, fontWeight: 700, fontSize: (g.H * 0.0185) + 'px', letterSpacing: '0.22em', textTransform: 'uppercase' });
      D.el('span', 'ht', hint, 'swipe');
      const ar = D.css(D.el('span', 'ar', hint), { width: (g.H * 0.038) + 'px', height: (g.H * 0.02) + 'px', display: 'inline-block' });
      ar.innerHTML = '<svg viewBox="0 0 40 20" width="100%" height="100%"><path d="M2 10 H36 M27 2 L37 10 L27 18" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    }
    return row;
  };

  /* Brand tile (R-PKG-05 translated): white rectangle, heavy black caps, top left. Placeholder text only. */
  C.brand = (root, text, g) => {
    const w = 0.152 * g.W, h = 0.044 * g.H;
    const b = D.css(D.el('div', 'logo', root, text || 'YOUR LOGO'), { position: 'absolute', left: g.x0 + 'px', top: g.y0 + 'px', width: w + 'px', height: h + 'px', background: '#fff', color: '#000', fontFamily: TK.type.grotesque.stack, fontWeight: 900, fontSize: (h * 0.36) + 'px', letterSpacing: '0.02em', display: 'flex', alignItems: 'center', justifyContent: 'center', whiteSpace: 'nowrap' });
    if (b.scrollWidth > w) b.style.fontSize = (h * 0.36 * w / b.scrollWidth * 0.94) + 'px';
    return b;
  };

  /* Paper card (as mosaic-redaction), drawn on a canvas context: rounded rectangle, serif ink text, serif numeral at the left. Returns the text px size. */
  C.card = (c, w, h, text, num, o) => {
    o = o || {};
    const r = h * 0.07, paper = o.paper || '#F2EFE6', ink = TK.color.ink_black.hex;
    c.save();
    c.fillStyle = paper; c.beginPath(); c.moveTo(r, 0); c.arcTo(w, 0, w, h, r); c.arcTo(w, h, 0, h, r); c.arcTo(0, h, 0, 0, r); c.arcTo(0, 0, w, 0, r); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(5,5,5,0.12)'; c.lineWidth = Math.max(1, h * 0.008); c.stroke();
    c.fillStyle = ink; c.textBaseline = 'middle'; c.textAlign = 'left';
    const serif = TK.type.serif.stack;
    const numPx = h * 0.62;
    c.font = '400 ' + numPx + 'px ' + serif; c.fillText(String(num), h * 0.34, h * 0.54);
    const x = h * 0.34 + numPx * 0.78 + h * 0.2, maxW = w - x - h * 0.3;
    let px = h * 0.34;
    for (let i = 0; i < 40; i++) { c.font = '400 ' + px + 'px ' + serif; if (c.measureText(text).width <= maxW) break; px *= 0.95; }
    c.fillText(text, x, h * 0.54);
    c.restore();
    return px;
  };

  /* True mosaic (not a blur): draw the card full size, average down to blocks of blockFrac x its type size, scale back up with no smoothing. */
  C.mosaicCard = (w, h, text, num, blockFrac, pad) => {
    const t1 = document.createElement('canvas'); t1.width = Math.ceil(w + 2 * pad); t1.height = Math.ceil(h + 2 * pad);
    const c1 = t1.getContext('2d'); c1.translate(pad, pad);
    const px = C.card(c1, w, h, text, num);
    const b = Math.max(4, Math.round(px * blockFrac));
    let cur = t1; const sw = Math.ceil(t1.width / b), sh = Math.ceil(t1.height / b);
    while (cur.width / 2 > sw && cur.height / 2 > sh) { const nx = document.createElement('canvas'); nx.width = Math.ceil(cur.width / 2); nx.height = Math.ceil(cur.height / 2); const nc = nx.getContext('2d'); nc.imageSmoothingEnabled = true; nc.imageSmoothingQuality = 'high'; nc.drawImage(cur, 0, 0, nx.width, nx.height); cur = nx; }
    const small = document.createElement('canvas'); small.width = sw; small.height = sh;
    const sc = small.getContext('2d'); sc.imageSmoothingEnabled = true; sc.imageSmoothingQuality = 'high'; sc.drawImage(cur, 0, 0, sw, sh);
    const out = document.createElement('canvas'); out.width = sw * b; out.height = sh * b;
    const oc = out.getContext('2d'); oc.imageSmoothingEnabled = false; oc.drawImage(small, 0, 0, sw, sh, 0, 0, sw * b, sh * b);
    return { canvas: out, block: b, px };
  };

  window.CAR = C;
})();
