#!/usr/bin/env python3
"""Generate design/design-reference.html: the single-file visual reference for the design system and every component
(colour tokens, type classes, motion numbers, safe zones, component previews with rule ids). QA and editors point at this file.
Usage: python3 tools/build_design_reference.py   (run after tools/build_registry.py and after rendering component previews)"""
import html, json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
tok = json.loads((root / "design/tokens.json").read_text())
reg = json.loads((root / "components/registry.json").read_text())["components"]
e = html.escape
sw = "".join(f'<div class="sw"><i style="background:{v["hex"]}"></i><b>{e(k)}</b><code>{e(v["hex"])}</code><small>{e(v.get("rule",""))} · tier {e(v.get("tier",""))}</small><p>{e(v.get("use",""))}</p></div>' for k, v in tok["color"].items() if isinstance(v, dict) and str(v.get("hex", "")).startswith("#"))
ty = "".join(f'<div class="ty"><span style="font-family:{v["stack"]};font-size:34px">{e(k)} · Hamburgefonstiv 0123456789</span><small>{e(v["stack"])} · {e(v.get("rule",""))} · tier {e(v.get("tier",""))}</small><p>{e(v.get("use",""))}</p></div>' for k, v in tok["type"].items())
mo = "".join(f"<tr><td>{e(k)}</td><td><code>{e(json.dumps({a: b for a, b in v.items() if a not in ('desc',)}))}</code></td><td>{e(v.get('desc',''))}</td></tr>" for k, v in tok["motion"].items())
cards = ""
for c in reg:
    d = root / "components" / c["name"]
    imgs = "".join(f'<img loading="lazy" src="../components/{c["name"]}/{p.name}" alt="{e(c["name"])} preview">' for p in sorted(d.glob("preview*.png")))
    cards += f'<section class="card" id="{c["name"]}"><h3>{e(c["name"])}</h3><div class="imgs">{imgs}</div><p>{e(c["summary"])}</p><small>rules: {e(c["rules"])} · tier {e(c["tier"])} · {e(c["status"])}</small><br><a href="../components/{c["name"]}/README.md">README</a> · <a href="../components/{c["name"]}/props.schema.json">props schema</a> · <a href="../components/{c["name"]}/check.py">QA checks</a></section>'
page = f"""<!doctype html><meta charset="utf-8"><title>DOAC-style design reference</title><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{{font:15px/1.5 -apple-system,Inter,Helvetica,Arial,sans-serif;margin:0;background:#0d0e10;color:#ececec}}main{{max-width:1240px;margin:auto;padding:32px}}h1{{font-size:34px}}h2{{margin-top:48px;border-bottom:1px solid #333;padding-bottom:6px}}
code{{background:#1b1d21;padding:1px 5px;border-radius:4px}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}}.sw{{background:#16181c;padding:12px;border-radius:10px}}.sw i{{display:block;height:48px;border-radius:6px;margin-bottom:8px;border:1px solid #333}}
.ty{{background:#16181c;padding:12px 16px;border-radius:10px;margin:10px 0}}small{{color:#9aa}}table{{border-collapse:collapse;width:100%}}td{{border-bottom:1px solid #2a2c31;padding:6px 8px;vertical-align:top}}
.cards{{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:18px}}.card{{background:#16181c;border-radius:12px;padding:14px}}.card h3{{margin:0 0 8px}}.imgs img{{width:100%;border-radius:8px;margin-bottom:6px}}a{{color:#8ab4ff}}</style>
<main><h1>DOAC-style design reference</h1><p>Single source of visual truth for the component library. Every value cites a rule id (<a href="../reference/RULE-INDEX.md">rule index</a>) and an evidence tier. Hex values are estimates from compressed video; font families are open-licence stand-ins for the measured classes. Unofficial; no DOAC media is included.</p>
<h2>Colour tokens (meaning, not decoration)</h2><div class="grid">{sw}</div>
<h2>Type classes</h2>{ty}
<h2>Motion and timing</h2><table>{mo}</table>
<h2>Components ({len(reg)})</h2><div class="cards">{cards}</div>
<h2>How QA uses this file</h2><p><code>qa/check_design.py</code> validates every overlay against <code>components/*/props.schema.json</code>, each component's <code>check.py</code> and <code>design/tokens.json</code>; <code>qa/coverage.py</code> forces a written USE/SKIP decision for every component. Change a value in <code>design/tokens.json</code>, run <code>tools/build_tokens.py</code>, then rebuild this page.</p></main>"""
(root / "design/design-reference.html").write_text(page)
print("wrote design/design-reference.html with", len(reg), "components")
