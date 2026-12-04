/* Thumbnail engine shared by thumbnail-address and thumbnail-quote (R-PKG-02 to R-PKG-10). Loaded AFTER doac.js and ident-helpers.js.
   One 1280x720 still. Every px value is written for 720p and scaled by u = frame height / 720.
   The two components differ only in the voice of the words (Title Case second person vs lowercase guest quote); layout, colour and the
   single red emphasis rectangle are identical, so the drawing lives here.
   All faces are ORIGINAL placeholder artwork (flat vector heads). Replace them with your own tight crops (R-PKG-03).            */
(function () {
  const D = window.DOAC;
  const TH = {};

  /* Placeholder head-and-shoulders, viewBox 400x560. Face (hairline to chin) spans y 95-335 = 240 units; eyes at y 192 = 40% down the face.
     open = mid-speech mouth (guest, R-PKG-03); closed = reacting host with mouth closed (R-PKG-04). */
  TH.faceSVG = function (o) {
    o = Object.assign({ open: false, hair: '#17110d', cloth: '#1c212b', skin0: '#f6d2b0', skin1: '#cf9a70', skin2: '#8a5a3c', id: 'f' }, o || {});
    const mouth = o.open
      ? '<path d="M168 282 Q200 270 232 282 Q226 312 200 314 Q174 312 168 282 Z" fill="#3a1410"/><path d="M174 282 Q200 273 226 282 L224 288 Q200 281 176 288 Z" fill="#f4efe8"/><path d="M182 304 Q200 312 218 304 Q200 300 182 304 Z" fill="#b5524c"/>'
      : '<path d="M170 288 Q200 296 230 288" fill="none" stroke="#6a2e26" stroke-width="6" stroke-linecap="round"/><path d="M176 296 Q200 304 224 296" fill="none" stroke="rgba(90,40,30,0.25)" stroke-width="4" stroke-linecap="round"/>';
    const brow = o.open
      ? '<path d="M128 166 Q158 150 188 164" fill="none" stroke="#24180f" stroke-width="10" stroke-linecap="round"/><path d="M212 164 Q242 150 272 166" fill="none" stroke="#24180f" stroke-width="10" stroke-linecap="round"/>'
      : '<path d="M128 170 Q158 160 188 166" fill="none" stroke="#24180f" stroke-width="10" stroke-linecap="round"/><path d="M212 160 Q244 146 274 160" fill="none" stroke="#24180f" stroke-width="10" stroke-linecap="round"/>';
    const k = o.id;
    return '<svg viewBox="0 0 400 560" width="100%" height="100%" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg"><defs>' +
      '<radialGradient id="' + k + 's" cx="42%" cy="34%" r="70%"><stop offset="0" stop-color="' + o.skin0 + '"/><stop offset="0.55" stop-color="' + o.skin1 + '"/><stop offset="1" stop-color="' + o.skin2 + '"/></radialGradient>' +
      '<linearGradient id="' + k + 'c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c3340"/><stop offset="1" stop-color="' + o.cloth + '"/></linearGradient></defs>' +
      '<path d="M0 560 C10 450 80 404 200 396 C320 404 390 450 400 560 Z" fill="url(#' + k + 'c)"/>' +
      '<path d="M158 318 L158 404 Q200 432 242 404 L242 318 Z" fill="' + o.skin2 + '"/>' +
      '<path d="M158 372 Q200 400 242 372 L242 404 Q200 432 158 404 Z" fill="rgba(0,0,0,0.28)"/>' +
      '<ellipse cx="96" cy="208" rx="15" ry="30" fill="' + o.skin1 + '"/><ellipse cx="304" cy="208" rx="15" ry="30" fill="' + o.skin1 + '"/>' +
      '<ellipse cx="200" cy="205" rx="106" ry="132" fill="url(#' + k + 's)"/>' +
      '<path d="M92 190 C80 76 150 44 204 44 C262 44 322 76 308 190 C292 128 252 108 200 108 C150 108 110 128 92 190 Z" fill="' + o.hair + '"/>' +
      brow +
      '<ellipse cx="158" cy="194" rx="17" ry="9.5" fill="#f3efe9"/><ellipse cx="242" cy="194" rx="17" ry="9.5" fill="#f3efe9"/>' +
      '<circle cx="158" cy="194" r="7.5" fill="#2a1a12"/><circle cx="242" cy="194" r="7.5" fill="#2a1a12"/><circle cx="160" cy="192" r="2.2" fill="#fff"/><circle cx="244" cy="192" r="2.2" fill="#fff"/>' +
      '<path d="M198 200 Q188 238 196 250 Q206 254 214 248" fill="none" stroke="rgba(80,40,25,0.38)" stroke-width="6" stroke-linecap="round"/>' +
      mouth + '</svg>';
  };

  /* Place one face. cx = head centre as fraction of frame width; faceFrac = forehead-to-chin as a fraction of frame height (R-PKG-03: 0.55-0.75);
     eyeFrac = eye line as a fraction of frame height (0.25-0.45). The svg is larger than the frame at the bottom and is cropped by it. */
  TH.face = function (parent, H, W, o) {
    const s = o.faceFrac * H / 240;                        // px per svg unit
    const w = 400 * s, h = 560 * s;
    const wrap = D.css(D.el('div', 'face', parent), { position: 'absolute', left: (o.cx * W - 200 * s) + 'px', top: (o.eyeFrac * H - 192 * s) + 'px', width: w + 'px', height: h + 'px',
      transform: 'rotate(' + (o.tilt || 0) + 'deg)', transformOrigin: '50% 60%', filter: 'brightness(' + (o.lift || 1.08) + ') saturate(1.05)' });
    wrap.innerHTML = TH.faceSVG(o.art);
    return wrap;
  };

  /* Dark near-black ground (R-PKG-02: #000000, #020001, #010101, #120805 sampled; or a dark blue-grey blurred studio). */
  TH.background = function (root, kind, W, H, u) {
    if (kind === 'studio') {
      root.style.background = 'radial-gradient(90% 120% at 50% 35%, #1d2633 0%, #0e131b 55%, #05070a 100%)';
      [[0.30, 0.22, 90, 0.10], [0.52, 0.16, 60, 0.07], [0.74, 0.28, 110, 0.09], [0.62, 0.62, 70, 0.06], [0.14, 0.70, 80, 0.07]].forEach(b => {
        D.css(D.el('div', 'bokeh', root), { position: 'absolute', left: (b[0] * W - b[2] * u) + 'px', top: (b[1] * H - b[2] * u) + 'px', width: (2 * b[2] * u) + 'px', height: (2 * b[2] * u) + 'px', borderRadius: '50%', background: 'rgba(120,150,190,' + b[3] + ')', filter: 'blur(' + (14 * u) + 'px)' });
      });
    } else root.style.background = '#050505';
  };

  /* Draw the whole thumbnail into document.body. p = props, family = 'address' | 'quote'. */
  TH.build = function (p, family) {
    const H = D.H(), W = D.W(), u = H / 720, TK = D.TK;
    const root = D.css(D.el('div', 'thumb', document.body), { position: 'fixed', inset: 0, overflow: 'hidden' });
    TH.background(root, p.background || 'black', W, H, u);
    const two = (p.faces || 'two') !== 'single';

    /* faces (R-PKG-03): guest LEFT, mid-speech, cropped by the edge; host RIGHT, reacting, mouth closed */
    const faceFrac = p.faceFrac != null ? p.faceFrac : 0.55, eyeFrac = p.eyeFrac != null ? p.eyeFrac : 0.34;
    const fl = D.el('div', 'faces', root); D.css(fl, { position: 'absolute', inset: 0 });
    TH.face(fl, H, W, { cx: two ? 0.075 : 0.2, faceFrac: two ? faceFrac : faceFrac * 1.12, eyeFrac, tilt: -3, art: { open: true, id: 'g', hair: '#17110d', cloth: '#1d222c' } });
    if (two) TH.face(fl, H, W, { cx: 0.925, faceFrac, eyeFrac: eyeFrac + 0.01, tilt: 2, art: { open: false, id: 'h', hair: '#2b2622', cloth: '#171a21', skin0: '#f2c9a4', skin1: '#c68f66', skin2: '#7e5237' } });
    // edge falloff so the faces sit into the black and skin stays the second-brightest thing after the text (R-PKG-02)
    if (two) D.css(D.el('div', 'fall', root), { position: 'absolute', inset: 0, background: 'linear-gradient(90deg, rgba(5,5,5,0) 0%, rgba(5,5,5,0) 18%, rgba(5,5,5,0.72) 36%, rgba(5,5,5,0.72) 64%, rgba(5,5,5,0) 82%, rgba(5,5,5,0) 100%)' });

    /* logo (R-PKG-05): white rectangle, heavy black caps, about 164 x 60 px at x 36, y 30 (measured 150-170 x 58-62 at x 33-200, y 28-90). Placeholder text only. */
    if (p.logo !== false) {
      const lw = (p.logoW || 164) * u, lh = (p.logoH || 60) * u;
      const lg = D.css(D.el('div', 'logo', root, p.logoText || 'YOUR LOGO'), { position: 'absolute', left: (36 * u) + 'px', top: (30 * u) + 'px', width: lw + 'px', height: lh + 'px', background: '#fff', color: '#000',
        fontFamily: TK.type.grotesque.stack, fontWeight: 900, fontSize: (21 * u) + 'px', letterSpacing: '0.02em', display: 'flex', alignItems: 'center', justifyContent: 'center', whiteSpace: 'nowrap' });
      if (lg.scrollWidth > lw) lg.style.fontSize = (21 * u * lw / lg.scrollWidth * 0.94) + 'px';
    }

    /* claim (R-PKG-06): white heavy neo-grotesque, centred, NO outline, shadow or glow; cap height 100-150 px; box on ONE word or line (R-PKG-07) */
    const red = p.boxRed || '#FE0000';
    const capFrac = p.capFrac != null ? p.capFrac : 0.14;
    const colW = (p.widthFrac != null ? p.widthFrac : 0.56) * W;
    const colX = (two ? 0.5 : 0.65) * W;
    const ratio = IDENT.capRatio(TK.type.grotesque.stack.split(',')[0].replace(/'/g, ''), 900);
    let fs = capFrac * H / ratio;
    const lines = p.lines || [];
    const block = D.css(D.el('div', 'claim', root), { position: 'absolute', left: colX + 'px', top: ((p.centerY != null ? p.centerY : 0.53) * H) + 'px', transform: 'translate(-50%,-50%)',
      display: 'flex', flexDirection: 'column', alignItems: 'center', fontFamily: TK.type.grotesque.stack, fontWeight: 900, color: '#fff', whiteSpace: 'nowrap', letterSpacing: '-0.01em', lineHeight: 1.02 });
    const rows = lines.map(l => {
      const row = D.css(D.el('div', 'ln', block), { fontSize: fs + 'px', display: 'flex', alignItems: 'center', justifyContent: 'center' });
      row.dataset.pitch = (l.boxLine || l.boxWord) ? '1.08' : '0.95'; row.style.height = (fs * parseFloat(row.dataset.pitch)) + 'px';
      const bw = l.boxWord, whole = !!l.boxLine;
      const mk = (txt, boxed) => {
        const sp = D.el('span', boxed ? 'bx' : 'tx', row, txt);
        if (boxed) D.css(sp, { background: red, color: '#fff', padding: '0.03em 0.17em 0.1em', borderRadius: '0', display: 'inline-block', lineHeight: 1 });
        return sp;
      };
      if (whole) mk(l.text, true);
      else if (bw && l.text.indexOf(bw) >= 0) {
        const i = l.text.indexOf(bw), pre = l.text.slice(0, i), post = l.text.slice(i + bw.length);
        if (pre) mk(pre.replace(/ $/, ' '), false); mk(bw, true); if (post) mk(post.replace(/^ /, ' '), false);
      } else mk(l.text, false);
      return row;
    });
    // one common size for all lines: shrink until the widest line fits the column
    let widest = 0; rows.forEach(r => { widest = Math.max(widest, r.scrollWidth, r.getBoundingClientRect().width); });
    if (widest > colW) { const k = colW / widest; fs *= k; rows.forEach(r => { r.style.fontSize = fs + 'px'; r.style.height = (fs * parseFloat(r.dataset.pitch)) + 'px'; }); }
    document.body.setAttribute('data-cap-px', (fs * ratio / u).toFixed(1));      // cap height in 720p px, for QA
    document.body.setAttribute('data-box-lines', rows.filter(r => r.querySelector('.bx')).length);
    if (p.safe) {                                                                 // debug aid: draw the 52% centre column
      D.css(D.el('div', 'safe', root), { position: 'absolute', left: (0.24 * W) + 'px', width: (0.52 * W) + 'px', top: 0, bottom: 0, border: '1px dashed rgba(255,255,255,0.35)' });
    }
  };

  window.THUMB = TH;
})();
