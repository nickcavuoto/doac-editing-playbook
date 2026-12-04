/* Shared runtime for every component. A component is a pure function of time:
   props (from the URL hash) + t (seconds, from ?t=) -> one frame. No timers, so renders are deterministic.
   Open  template.html?t=1.2#props=<urlencoded JSON>  or use components/_lib/render.py. */
(function () {
  const TK = window.DOAC_TOKENS;
  const q = new URLSearchParams(location.search);
  const FPS = parseFloat(q.get('fps') || '25');
  const T = parseFloat(q.get('t') || '0');
  let props = {};
  try { props = JSON.parse(decodeURIComponent(location.hash.replace(/^#props=/, '')) || '{}'); } catch (e) { props = {}; }
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const ease = x => x * x * (3 - 2 * x);                    // smoothstep
  const frames = n => n / FPS;                              // frames -> seconds
  const prog = (t, start, dur) => clamp((t - start) / Math.max(dur, 1e-6));
  const css = (el, o) => { Object.assign(el.style, o); return el; };
  const el = (tag, cls, parent, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; if (parent) parent.appendChild(e); return e; };
  const H = () => window.innerHeight, W = () => window.innerWidth;
  const color = k => (TK.color[k] || {}).hex || k;           // token name or literal colour

  /* Synthetic preview plate: a dark, defocused room with a head-and-shoulders silhouette on one side.
     It is original artwork for previews only (never DOAC footage). props.plate: 'none' | 'left-face' | 'right-face' | 'centre-face' | 'black' | 'grey' */
  function plate(kind) {
    const root = document.getElementById('plate') || el('div', 'plate', document.body); root.id = 'plate';
    css(root, { position: 'fixed', inset: 0, zIndex: -1, overflow: 'hidden' });
    if (!kind || kind === 'none') { root.style.background = 'transparent'; return root; }
    if (kind === 'black') { root.style.background = '#050505'; return root; }
    if (kind === 'grey') { root.style.background = 'linear-gradient(135deg,#3a3d42,#15171a)'; return root; }
    root.style.background = 'radial-gradient(120% 90% at 30% 20%, #2b2f36 0%, #14161a 55%, #08090b 100%)';
    const x = kind === 'left-face' ? 0.27 : kind === 'right-face' ? 0.73 : 0.5;
    const s = el('div', 'sil', root);
    css(s, { position: 'absolute', left: (x * 100) + '%', bottom: '-2%', width: '34%', height: '86%', transform: 'translateX(-50%)' });
    s.innerHTML = '<svg viewBox="0 0 200 260" width="100%" height="100%" preserveAspectRatio="xMidYMax meet"><defs><radialGradient id="g" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="#8a8f98"/><stop offset="1" stop-color="#3a3d44"/></radialGradient><filter id="b"><feGaussianBlur stdDeviation="1.6"/></filter></defs><g filter="url(#b)" fill="url(#g)"><ellipse cx="100" cy="82" rx="38" ry="48"/><path d="M20 260 C28 178 62 146 100 146 C138 146 172 178 180 260 Z"/></g></svg>';
    return root;
  }

  /* Run fn(props, T, helpers) once the document and fonts are ready, then mark <body data-ready>. */
  function run(fn) {
    const go = () => { plate(props.plate); fn(props, T, { clamp, ease, frames, prog, css, el, color, FPS, TK, H, W }); document.body.setAttribute('data-ready', '1'); };
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(go);
  }
  window.DOAC = { TK, props, T, FPS, clamp, ease, frames, prog, css, el, color, plate, run, H, W };
})();
