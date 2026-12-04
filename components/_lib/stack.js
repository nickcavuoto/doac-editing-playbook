/* Word-stack engine shared by word-stack-caption, host-question-caption, number-display and quote-card.
   words: [{t, text, role, br?}]  roles: connective | payload | reflective | friction | positive | number | money | host | quote | asterisk
   Rules: R-CAP-07 (1-4 lines, 2-4 words per line, beside the face), R-CAP-13/14/18/19/20/21/22/24/25/27/28/30/31/33/35/36/38. */
(function () {
  const D = window.DOAC, TK = D.TK;
  function roleStyle(role, mode, basepx, scale) {
    const big = basepx * scale, c = TK.color, t = TK.type;
    const S = { fontFamily: t.grotesque.stack, fontWeight: 600, color: c.speaker_white.hex, fontSize: basepx + 'px', textTransform: 'lowercase', letterSpacing: '0', lineHeight: 1 };
    switch (role) {
      case 'connective': return S;
      case 'connective-italic': return { ...S, fontStyle: 'italic', fontWeight: 400 };
      case 'payload': return { ...S, fontWeight: 900, textTransform: 'uppercase', fontSize: big + 'px' };
      case 'reflective': return { ...S, fontFamily: t.serif.stack, fontWeight: 400, fontSize: big * 0.98 + 'px', fontStyle: 'italic' };
      case 'friction': return { ...S, fontFamily: t.stencil.stack, fontWeight: 700, textTransform: 'uppercase', fontSize: big * 1.04 + 'px', color: c.friction_red.hex, letterSpacing: '0.01em' };
      case 'positive': return { ...S, fontWeight: 900, textTransform: 'uppercase', fontSize: big + 'px', color: c.positive_green.hex, glow: true };
      case 'number': return { ...S, fontFamily: t.display.stack, fontWeight: 400, textTransform: 'none', fontSize: big * 1.1 + 'px', color: c.positive_green.hex, glow: true };
      case 'money': return { ...S, fontFamily: t.display.stack, fontWeight: 400, textTransform: 'none', fontSize: big * 1.1 + 'px', color: c.money_cyan.hex, glow: true };
      case 'host': return { ...S, color: c.host_amber.hex, fontStyle: 'italic', fontSize: basepx * 1.25 + 'px', fontWeight: 600 };
      case 'quote': return { ...S, fontFamily: t.serif.stack, fontStyle: 'italic', fontWeight: 400, textTransform: 'none', fontSize: big * 0.9 + 'px' };
      default: return S;
    }
  }
  function build(host, p, T) {
    const H = D.H(), W = D.W(), fpsF = D.FPS;
    const base0 = (p.baseFrac || TK.scale.connective_height_frac_of_frame_h.value) * H;
    const scale = p.payloadScale || TK.scale.payload_vs_connective.default;
    const side = p.side || 'right';
    const maxW = (p.widthFrac || 0.38) * W;
    const box = D.css(D.el('div', 'stack', host), { position: 'absolute', top: ((p.topFrac != null ? p.topFrac : 0.22) * 100) + '%', display: 'flex', flexDirection: 'column', gap: (base0 * 0.28) + 'px', alignItems: side === 'right' ? 'flex-start' : 'flex-end', textShadow: TK.shadow.css_720p.replace(/3px 3px 6px/, (H * 0.0042) + 'px ' + (H * 0.0042) + 'px ' + (H * 0.0083) + 'px') });
    if (side === 'right') box.style.left = ((p.leftFrac != null ? p.leftFrac : 0.56) * 100) + '%'; else box.style.right = ((p.rightFrac != null ? p.rightFrac : 0.56) * 100) + '%';
    // group words into lines
    const lines = []; let cur = [];
    (p.words || []).forEach((w, i) => { cur.push(w); if (w.br || i === p.words.length - 1) { lines.push(cur); cur = []; } });
    const exitT = p.exitT != null ? p.exitT : Infinity;
    const exitKind = p.exit || 'cut';
    const entry = p.entry || 'pop';
    const blurFrames = p.blurFrames || 8;
    const spans = [];
    let baseNow = base0;
    const draw = () => {
      box.innerHTML = '';
      lines.forEach(ln => {
        const row = D.css(D.el('div', 'line', box), { display: 'flex', alignItems: 'baseline', gap: (baseNow * 0.28) + 'px', whiteSpace: 'nowrap' });
        ln.forEach(w => {
          const st = roleStyle(w.role || 'connective', p.mode, baseNow, scale);
          const s = D.el('span', 'w', row, w.text);
          D.css(s, { fontFamily: st.fontFamily, fontWeight: st.fontWeight, color: st.color, fontSize: st.fontSize, textTransform: st.textTransform, fontStyle: st.fontStyle || 'normal', lineHeight: 1, letterSpacing: st.letterSpacing || '0' });
          if (st.glow && !p.noGlow) s.style.textShadow = '0 0 ' + (baseNow * 0.3) + 'px ' + st.color + ', 0 0 ' + (baseNow * 0.7) + 'px ' + st.color + ', ' + box.style.textShadow;
          if (w.color) s.style.color = D.color(w.color);
          const age = T - (w.t || 0);
          let vis = age >= 0, blur = 0;
          if (entry === 'blur-resolve' || w.entry === 'blur-resolve') { blur = (1 - D.clamp(age / D.frames(w.blurFrames || blurFrames))) * H * 0.011; }
          if (w.heldBlur) blur = Math.max(blur, H * 0.011 * 0.8);   // R-CAP-36 trailing words stay soft
          if (T >= exitT) { if (exitKind === 'cut') vis = false; else { const e = D.clamp((T - exitT) / D.frames(3)); blur = Math.max(blur, e * H * 0.012); vis = e < 1; } }
          s.style.visibility = vis ? 'visible' : 'hidden';
          if (blur > 0.2) s.style.filter = 'blur(' + blur.toFixed(2) + 'px)';
          spans.push(s);
        });
      });
    };
    draw();
    // fit to column width (shrink everything proportionally; keeps the payload:connective ratio)
    for (let i = 0; i < 12 && box.getBoundingClientRect().width > maxW; i++) { baseNow *= 0.94; draw(); }
    box.dataset.fit = (baseNow / base0).toFixed(3);
    return box;
  }
  window.DOACStack = { build, roleStyle };
})();
