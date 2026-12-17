#!/usr/bin/env python3
"""Render high-DPI PNG brand specimens dynamically from tokens.json, tokens.css and local .woff2 fonts."""

from __future__ import annotations

import base64
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "specimens"
FONTS_DIR = ROOT / "assets" / "fonts"
TOKENS_JSON_PATH = ROOT / "tokens" / "tokens.json"
TOKENS_CSS_PATH = ROOT / "tokens" / "tokens.css"
TOKENS = json.loads(TOKENS_JSON_PATH.read_text(encoding="utf-8"))
TOKENS_CSS = TOKENS_CSS_PATH.read_text(encoding="utf-8")


def find_browser() -> str:
    for candidate in ("chromium", "google-chrome", "chromium-browser"):
        found = shutil.which(candidate)
        if found:
            return found
    raise RuntimeError("No se encontró chromium/google-chrome en PATH")


def dark_scope_css(data: dict) -> str:
    d = data["colors"]["dark"]
    ink_dark = data["colors"]["pills"]["inkDark"]
    return f"""
.dark-scope {{
  --bg: {d['bg'].lower()};
  --band-bg: {d['bandBg'].lower()};
  --surface: {d['surface'].lower()};
  --note-bg: {d['noteBg'].lower()};
  --tile-bg: {d['tileBg'].lower()};
  --well-bg: {d['wellBg'].lower()};
  --key-shadow: {d['keyShadow'].lower()};
  --ink: {d['ink'].lower()};
  --ink-soft: {d['inkSoft'].lower()};
  --muted: {d['muted'].lower()};
  --accent: {d['accent'].lower()};
  --accent-fill: {d['accentFill'].lower()};
  --accent-on-fill: {d['accentOnFill'].lower()};
  --accent-ink: {d['accentInk'].lower()};
  --accent-ring: {d['accentRing']};
  --led: {d['led'].lower()};
  --led-ink: {d['ledInk'].lower()};
  --danger: {d['danger'].lower()};
  --grid-line: {d['gridLine']};
  --well: {d['well'].lower()};
  --well-border: {d['wellBorder']};
  --well-outline: {d['wellOutline']};
  --well-shadow: {d['wellShadow']};
  --bezel: {d['bezel']};
  --bezel-hi: {d['bezelHi']};
  --tile-border: {d['tileBorder']};
  --rule: {d['rule']};
  --rule-strong: {d['ruleStrong']};
  --hover: {d['hover']};
  --pill-ink-bg: {ink_dark['bg'].lower()};
  --pill-ink-ink: {ink_dark['ink'].lower()};
  color: var(--ink);
}}
"""


def matrix_svg_inline(pattern: list[int], accent_hex: str, size: int = 24) -> str:
    mark = TOKENS["colors"]["mark"]
    coords = [7.0, 13.75, 20.5]
    rects = [
        f'<rect x="0.5" y="0.5" width="31" height="31" rx="6" fill="{mark["housing"].lower()}" stroke="rgba(244,244,239,0.20)" stroke-width="1"/>'
    ]
    for idx, val in enumerate(pattern):
        row, col = divmod(idx, 3)
        x, y = coords[col], coords[row]
        if val == 0:
            rects.append(f'<rect x="{x:g}" y="{y:g}" width="4.5" height="4.5" rx="1" fill="{mark["pixelOn"].lower()}" opacity="0.28"/>')
        elif val == 1:
            rects.append(f'<rect x="{x:g}" y="{y:g}" width="4.5" height="4.5" rx="1" fill="{mark["pixelOn"].lower()}"/>')
        else:
            rects.append(f'<rect x="{x:g}" y="{y:g}" width="4.5" height="4.5" rx="1" fill="{accent_hex.lower()}"/>')
    return f'<svg width="{size}" height="{size}" viewBox="0 0 32 32" xmlns="http://www.w3.org/2000/svg">{"".join(rects)}</svg>'


BASE_CSS = (
    TOKENS_CSS.replace("../assets/fonts/", f"file://{FONTS_DIR}/")
    + dark_scope_css(TOKENS)
    + """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  background: transparent;
  font-family: var(--font-mono);
  font-variant-ligatures: none;
  font-variant-numeric: tabular-nums;
  -webkit-font-smoothing: antialiased;
  color: var(--ink);
}
code, pre { font-variant-ligatures: normal; }
.canvas {
  width: 1200px;
  overflow: hidden;
  border-radius: var(--radius-frame);
  border: 1px solid var(--rule-strong);
  background: var(--bg);
}
.grid-bg {
  background-color: var(--band-bg);
  background-image:
    linear-gradient(to right, var(--grid-line) 1px, transparent 1px),
    linear-gradient(to bottom, var(--grid-line) 1px, transparent 1px);
  background-size: var(--grid-cell) var(--grid-cell);
}
.pixel {
  font-family: var(--font-display);
  font-weight: 400;
  font-synthesis: none;
  letter-spacing: 0.01em;
}
.kicker {
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 75%;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: 11px;
  color: var(--muted);
}
.idx {
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 62.5%;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}
.led {
  display: inline-block;
  width: 7px;
  height: 7px;
  border-radius: var(--radius-full);
  background: var(--led);
  box-shadow: 0 0 0 2px color-mix(in srgb, var(--led) 22%, transparent);
  vertical-align: middle;
}
.pill-solid {
  display: inline-flex;
  align-items: center;
  padding: 3px 7px;
  border-radius: var(--radius-xs);
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 75%;
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  line-height: 1.1;
}
.pill-mineral {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 7px;
  border-radius: var(--radius-xs);
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 75%;
  font-size: 11px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  line-height: 1.1;
  border: 1px solid var(--bezel);
  background: color-mix(in srgb, var(--pill-c) 18%, var(--surface));
  color: var(--ink);
}
.pill-dot {
  width: 6px;
  height: 6px;
  border-radius: 1px;
  background: var(--pill-c);
}
.key {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 6px 11px;
  border-radius: var(--radius-sm);
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 2px solid var(--key-shadow);
  box-shadow: inset 0 1px 0 var(--bezel-hi);
  color: var(--ink);
  font-size: 12px;
}
.well {
  background: var(--well);
  border: 1px solid var(--well-outline);
  box-shadow: var(--well-shadow);
  border-radius: var(--radius-md);
}
"""
)


def wrap_html(body: str, extra_css: str = "") -> str:
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<style>
{BASE_CSS}
{extra_css}
</style>
</head>
<body>
{body}
</body>
</html>
"""


def hero_html() -> tuple[str, int]:
    L = TOKENS["colors"]["light"]
    D = TOKENS["colors"]["dark"]
    P = TOKENS["colors"]["pills"]
    brand_svg = matrix_svg_inline(TOKENS["matrix3x3"]["brand"], TOKENS["colors"]["mark"]["pixelAccent"], 22)

    extra = f"""
.hero {{
  display: grid;
  grid-template-columns: 1fr 12px 1fr;
  height: 396px;
}}
.deck {{
  padding: 24px 30px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
}}
.hinge {{
  background: linear-gradient(90deg, {L['keyShadow']} 0%, #7d8077 48%, #262824 52%, {D['keyShadow']} 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  padding: 18px 0;
}}
.hinge-tag {{
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 62.5%;
  font-size: 10px;
  color: {D['ink']};
  background: rgba(20, 21, 19, 0.78);
  padding: 3px 2px;
  border-radius: 2px;
}}
.topbar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 11px;
  color: var(--muted);
  border-bottom: 1px solid var(--rule);
  padding-bottom: 10px;
}}
.brand-lockup {{ display: inline-flex; align-items: center; gap: 8px; color: var(--ink); }}
.status {{ display: inline-flex; align-items: center; gap: 6px; color: var(--ink-soft); }}
.screen-well {{
  padding: 18px 20px;
  margin: 14px 0;
}}
.mode-row {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  font-size: 11px;
}}
.mode-tag {{
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 3px 8px;
  border-radius: var(--radius-xs);
  background: var(--surface);
  border: 1px solid var(--bezel);
  color: var(--ink-soft);
}}
.swatch-dot {{
  width: 9px; height: 9px; border-radius: 2px;
  border: 1px solid var(--rule-strong);
}}
.brand-title {{ font-size: 36px; line-height: 1.2; color: var(--ink); margin-bottom: 8px; }}
.brand-sub {{ font-size: 12.5px; color: var(--ink-soft); line-height: 1.5; max-width: 470px; }}
.key-row {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
.key-focus {{
  border-color: var(--accent-ink);
  box-shadow: 0 0 0 2px var(--accent-ring), inset 0 1px 0 var(--bezel-hi);
}}
"""
    body = f"""
<div class="canvas hero">
  <section class="deck grid-bg">
    <div class="topbar">
      <span class="brand-lockup">{brand_svg}<span class="idx">42.8°N // BRAND v{TOKENS['version']}</span></span>
      <span class="status"><span class="led"></span><span class="idx">ONLINE</span></span>
    </div>
    <div class="well screen-well">
      <div class="mode-row">
        <span class="mode-tag"><span class="swatch-dot" style="background:{L['bg']}"></span><span>PUTTY STONE · {L['bg']}</span></span>
        <span class="idx" style="color:var(--accent-ink)">ACCENT {L['accentInk']}</span>
      </div>
      <h1 class="pixel brand-title">alpefe / polaper</h1>
      <p class="brand-sub">Hardware táctil japonés Y2K + calma Japandi mate. Rigor de instrumento, fuentes locales y cero ruido.</p>
    </div>
    <div class="key-row">
      <span class="key key-focus"><span class="pill-mineral" style="--pill-c:{P['amber']['bg']}"><span class="pill-dot"></span>OPT</span><span>Optics</span></span>
      <span class="key"><span class="pill-mineral" style="--pill-c:{P['lime']['bg']}"><span class="pill-dot"></span>DEV</span><span>Hardware</span></span>
      <span class="key"><span class="pill-mineral" style="--pill-c:{P['violet']['bg']}"><span class="pill-dot"></span>AGT</span><span>Agents</span></span>
      <span class="key"><span class="pill-mineral" style="--pill-c:{P['coral']['bg']}"><span class="pill-dot"></span>ARC</span><span>Systems</span></span>
    </div>
  </section>

  <div class="hinge">
    <span class="hinge-tag">L</span>
    <span class="hinge-tag">R</span>
  </div>

  <section class="deck grid-bg dark-scope">
    <div class="topbar">
      <span class="brand-lockup">{brand_svg}<span class="idx">ARK PIXEL 12PX + OPENMONO</span></span>
      <span class="status"><span class="led"></span><span class="idx">SIL OFL 1.1</span></span>
    </div>
    <div class="well screen-well">
      <div class="mode-row">
        <span class="mode-tag"><span class="swatch-dot" style="background:{D['bg']}"></span><span>ANODIZED CHARCOAL · {D['bg']}</span></span>
        <span class="idx" style="color:var(--accent-ink)">WELL {D['wellBg']}</span>
      </div>
      <h1 class="pixel brand-title">alpefe / polaper</h1>
      <p class="brand-sub">Cero marketing, cero CDN, cero métricas inventadas. Ingeniería práctica en .NET, Rust, IA, hardware y fotografía.</p>
    </div>
    <div class="key-row">
      <span class="key key-focus"><span class="idx" style="color:var(--accent-ink)">FOCUS</span><span>{D['accentInk']}</span></span>
      <span class="key"><span class="led"></span><span>{D['led']}</span></span>
      <span class="key"><span class="idx" style="color:var(--muted)">GRID</span><span>24 PX</span></span>
      <span class="key"><span class="idx" style="color:var(--muted)">SUBSET</span><span>12 KB</span></span>
    </div>
  </section>
</div>
"""
    return wrap_html(body, extra), 396


def palette_html() -> tuple[str, int]:
    L = TOKENS["colors"]["light"]
    D = TOKENS["colors"]["dark"]
    P = TOKENS["colors"]["pills"]

    extra = """
.sheet { padding: 24px 28px; background: var(--bg); }
.hdr {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 16px; padding-bottom: 10px; border-bottom: 1px solid var(--rule);
}
.hdr h2 { font-size: 24px; line-height: 1.25; }
.no-pure {
  font-size: 11px; color: var(--ink-soft); background: var(--surface);
  border: 1px solid var(--bezel); border-radius: var(--radius-sm); padding: 4px 10px;
}
.no-pure b { color: var(--danger); }
.themes { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 16px; }
.theme-card {
  border-radius: var(--radius-lg);
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  padding: 16px;
  background: var(--bg);
}
.theme-hdr {
  display: flex; justify-content: space-between; align-items: center;
  margin-bottom: 12px;
}
.theme-title { font-size: 24px; line-height: 1.1; color: var(--ink); }
.swatch-grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 7px; }
.sw {
  background: var(--surface);
  border: 1px solid var(--bezel);
  border-radius: var(--radius-sm);
  overflow: hidden;
}
.sw-color { height: 36px; border-bottom: 1px solid var(--bezel); }
.sw-meta { padding: 5px 6px; }
.sw-tok { font-size: 9px; font-weight: 700; font-stretch: 75%; letter-spacing: 0.01em; color: var(--ink); display: block; white-space: nowrap; }
.sw-hex { font-size: 9.5px; color: var(--muted); display: block; margin-top: 2px; }
.pills-tray { padding: 14px 16px; }
.pills-grid { display: grid; grid-template-columns: repeat(7, 1fr); gap: 9px; margin-top: 10px; }
.pill-card {
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 2px solid var(--key-shadow);
  border-radius: var(--radius-md);
  padding: 9px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.pill-samples { display: flex; flex-direction: column; gap: 5px; }
.pill-hex { font-size: 9.5px; color: var(--muted); line-height: 1.35; }
.pill-dom { font-size: 10px; color: var(--ink-soft); line-height: 1.3; }
"""
    light_swatches = [
        ("--bg", L["bg"]),
        ("--surface", L["surface"]),
        ("--well-bg", L["wellBg"]),
        ("--tile-bg", L["tileBg"]),
        ("--key-shadow", L["keyShadow"]),
        ("--ink", L["ink"]),
        ("--ink-soft", L["inkSoft"]),
        ("--muted", L["muted"]),
        ("--accent-fill", L["accentFill"]),
        ("--accent-ink", L["accentInk"]),
        ("--led-ink", L["ledInk"]),
        ("--danger", L["danger"]),
    ]
    dark_swatches = [
        ("--bg", D["bg"]),
        ("--surface", D["surface"]),
        ("--well-bg", D["wellBg"]),
        ("--tile-bg", D["tileBg"]),
        ("--key-shadow", D["keyShadow"]),
        ("--ink", D["ink"]),
        ("--ink-soft", D["inkSoft"]),
        ("--muted", D["muted"]),
        ("--accent-fill", D["accentFill"]),
        ("--accent-ink", D["accentInk"]),
        ("--led", D["led"]),
        ("--danger", D["danger"]),
    ]
    pill_rows = [
        ("AMBER", P["amber"]["bg"], P["amber"]["ink"], "Óptica, cámara, Kotlin, Python"),
        ("CORAL", P["coral"]["bg"], P["coral"]["ink"], "Rust, CLI, utilidades"),
        ("LIME", P["lime"]["bg"], P["lime"]["ink"], "Hardware, ESP32, nativo"),
        ("SKY", P["sky"]["bg"], P["sky"]["ink"], "Privados, drivers, infra"),
        ("TEAL", P["teal"]["bg"], P["teal"]["ink"], ".NET / C#, datos, memoria"),
        ("VIOLET", P["violet"]["bg"], P["violet"]["ink"], "IA, PyTorch, LoRA, MCP"),
        ("INK", P["inkLight"]["bg"], P["inkLight"]["ink"], "Toolkits, shell, skills"),
    ]

    def render_swatches(items: list[tuple[str, str]]) -> str:
        return "".join(
            f'<div class="sw"><div class="sw-color" style="background:{hx}"></div>'
            f'<div class="sw-meta"><span class="sw-tok">{tok}</span><span class="sw-hex">{hx}</span></div></div>'
            for tok, hx in items
        )

    pills_html = "".join(
        f'<div class="pill-card">'
        f'<div class="pill-samples">'
        f'<span class="pill-mineral" style="--pill-c:{bg};justify-content:center"><span class="pill-dot"></span>{name}</span>'
        f'<span class="pill-solid" style="background:{bg};color:{ink};justify-content:center">{name}</span>'
        f"</div>"
        f'<div class="pill-hex">bg {bg}<br>ink {ink}</div>'
        f'<div class="pill-dom">{dom}</div>'
        f"</div>"
        for name, bg, ink, dom in pill_rows
    )

    body = f"""
<div class="canvas sheet grid-bg">
  <div class="hdr">
    <div>
      <span class="kicker">01 · COLOR SYSTEM · WCAG AA/AAA VERIFIED</span>
      <h2 class="pixel">Superficies mate + acento calibrado</h2>
    </div>
    <div class="no-pure"><b>✕</b> Nunca #FFFFFF ni #000000 · Danger <b>{L['danger']}</b> / <b>{D['danger']}</b></div>
  </div>

  <div class="themes">
    <div class="theme-card">
      <div class="theme-hdr">
        <span class="pixel theme-title">Putty Stone</span>
        <span class="idx" style="color:var(--muted)">LIGHT MODE · AA+</span>
      </div>
      <div class="swatch-grid">{render_swatches(light_swatches)}</div>
    </div>

    <div class="theme-card dark-scope">
      <div class="theme-hdr">
        <span class="pixel theme-title">Anodized Charcoal</span>
        <span class="idx" style="color:var(--muted)">DARK MODE · OLED WELL</span>
      </div>
      <div class="swatch-grid">{render_swatches(dark_swatches)}</div>
    </div>
  </div>

  <div class="well pills-tray">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <span class="kicker">MICRO-PILLS MINERALES (OKLCH) · TINTADA EN CATÁLOGO / SÓLIDA EN ICONO</span>
      <span class="idx" style="font-size:11px;color:var(--muted)">OPENMONO CONDENSEDBOLD · 75%</span>
    </div>
    <div class="pills-grid">{pills_html}</div>
  </div>
</div>
"""
    return wrap_html(body, extra), 560


def typography_html() -> tuple[str, int]:
    D = TOKENS["colors"]["dark"]
    P = TOKENS["colors"]["pills"]
    extra = f"""
.sheet {{ padding: 24px 28px; }}
.hdr {{
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 16px; padding-bottom: 10px; border-bottom: 1px solid var(--rule);
}}
.hdr h2 {{ font-size: 24px; line-height: 1.25; }}
.cols {{ display: grid; grid-template-columns: 1.05fr 1fr; gap: 16px; }}
.panel {{
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  border-radius: var(--radius-lg);
  padding: 18px 20px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
}}
.panel-top {{
  display: flex; justify-content: space-between; align-items: center;
  border-bottom: 1px solid var(--rule); padding-bottom: 10px;
}}
.big-pixel {{ font-size: 36px; line-height: 1.2; color: var(--ink); }}
.glyphs {{
  padding: 12px 14px;
  font-size: 12px;
  line-height: 1.75;
  color: var(--ink-soft);
}}
.scale-strip {{ display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }}
.role-row {{
  display: grid; grid-template-columns: 152px 1fr; gap: 10px; align-items: baseline;
  padding: 8px 0; border-bottom: 1px solid var(--rule);
}}
.role-row:last-child {{ border-bottom: none; padding-bottom: 0; }}
.role-label {{ font-size: 10.5px; color: var(--muted); }}
.sample-reg {{ font-size: 13px; font-weight: 400; color: var(--ink); line-height: 1.5; }}
.sample-bold {{ font-size: 13px; font-weight: 700; color: var(--ink); }}
.sample-cond {{ font-size: 12.5px; font-weight: 700; font-stretch: 75%; letter-spacing: 0.08em; text-transform: uppercase; color: var(--ink); }}
.sample-xcond {{ font-size: 18px; font-weight: 700; font-stretch: 62.5%; letter-spacing: 0.06em; color: var(--ink); white-space: nowrap; }}
.code-chip {{
  background: {D['wellBg']}; color: {D['ink']};
  border-radius: var(--radius-md); padding: 10px 14px; font-size: 12px;
  border: 1px solid var(--rule-strong);
  display: flex; justify-content: space-between; align-items: center;
}}
"""
    body = f"""
<div class="canvas sheet grid-bg">
  <div class="hdr">
    <div>
      <span class="kicker">02 · SELF-HOSTED TYPOGRAPHY · INTEGER PIXEL GRID</span>
      <h2 class="pixel">Ark Pixel 12px + OpenMono</h2>
    </div>
    <span class="key"><span class="idx">WOFF2 LOCAL</span><span>12 / 24 / 36 / 48 PX · TABULAR-NUMS</span></span>
  </div>

  <div class="cols">
    <div class="panel">
      <div class="panel-top">
        <span class="kicker">DISPLAY · LOCKUPS · TITULARES CORTOS</span>
        <span class="pill-solid" style="background:{P['amber']['bg']};color:{P['amber']['ink']}">~12 KB SUBSET</span>
      </div>
      <div class="pixel big-pixel">Ark Pixel 12px<br>alpefe / 42.8°N</div>
      <div class="well pixel glyphs">
        ABCDEFGHIJKLMNÑOPQRSTUVWXYZ · 0123456789<br>
        abcdefghijklmnñopqrstuvwxyz · ← ↑ → ↓ ■ ▲ ● ◆<br>
        あいうえお カタカナ · Múltiplos estrictos: 12px · 24px · 36px · 48px
      </div>
      <div class="scale-strip">
        <span class="key"><span class="pixel" style="font-size:12px">12px · UI</span></span>
        <span class="key" style="border-color:var(--accent-ink);box-shadow:0 0 0 2px var(--accent-ring)"><span class="pixel" style="font-size:12px">SLOT 01</span></span>
        <span class="key"><span class="pixel" style="font-size:24px;line-height:1">24px</span></span>
      </div>
    </div>

    <div class="panel">
      <div class="panel-top">
        <span class="kicker">CUERPO · CÓDIGO · KICKERS · TELEMETRÍA</span>
        <span class="pill-solid" style="background:{P['inkLight']['bg']};color:{P['inkLight']['ink']}">OPENMONO ×5</span>
      </div>
      <div>
        <div class="role-row">
          <span class="role-label">Regular · 400 · 100%</span>
          <span class="sample-reg">Directo, seco y veraz. Las mínimas palabras que sigan siendo ciertas.</span>
        </div>
        <div class="role-row">
          <span class="role-label">Bold · 700 · 100%</span>
          <span class="sample-bold">Valores destacados y cabeceras técnicas</span>
        </div>
        <div class="role-row">
          <span class="role-label">Condensed · 75%</span>
          <span class="sample-cond">KICKERS DE SECCIÓN · MICRO-PILLS DE STACK</span>
        </div>
        <div class="role-row">
          <span class="role-label">ExtraCond · 62.5%</span>
          <span class="sample-xcond">01 02 03 04 · SLOT 01 · 42.8°N</span>
        </div>
      </div>
      <div class="code-chip">
        <code>ui: ligatures none &nbsp;|&nbsp; code: a != b -&gt; c === d</code>
        <span class="idx" style="color:{D['led']}">LOCAL</span>
      </div>
    </div>
  </div>
</div>
"""
    return wrap_html(body, extra), 456


def components_html() -> tuple[str, int]:
    L = TOKENS["colors"]["light"]
    P = TOKENS["colors"]["pills"]
    M = TOKENS["matrix3x3"]["lines"]

    extra = """
.sheet { padding: 24px 28px; }
.hdr {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 14px; padding-bottom: 10px; border-bottom: 1px solid var(--rule);
}
.hdr h2 { font-size: 24px; line-height: 1.25; }
.tactile-bar {
  padding: 14px 16px;
  display: grid;
  grid-template-columns: 1.38fr 1fr;
  gap: 14px;
  margin-bottom: 16px;
}
.btn-showcase { display: flex; flex-direction: column; gap: 10px; }
.btn-row { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.btn-tactile {
  padding: 7px 12px;
  border-radius: var(--radius-sm);
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 2px solid var(--key-shadow);
  box-shadow: inset 0 1px 0 var(--bezel-hi);
  font-size: 12px;
  font-weight: 500;
  color: var(--ink);
}
.btn-hover { transform: translateY(-1px); border-color: var(--rule-strong); }
.btn-active { transform: translateY(1px); border-bottom-width: 1px; background: var(--surface); }
.btn-focus {
  border-color: var(--accent-ink);
  box-shadow: 0 0 0 2px var(--accent-ring), inset 0 1px 0 var(--bezel-hi);
}
.btn-primary {
  background: var(--accent-fill);
  color: var(--accent-on-fill);
  border-color: var(--accent-ink);
  border-bottom: 2px solid var(--accent-ink);
  font-weight: 700;
}
.btn-disabled {
  opacity: 0.45;
  border-bottom-width: 1px;
  box-shadow: none;
}
.input-well {
  display: flex; align-items: center; justify-content: space-between;
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  background: var(--surface);
  border: 1px solid var(--well-outline);
  box-shadow: inset 0 1px 2px rgba(28, 29, 26, 0.10);
  font-size: 11.5px;
  color: var(--ink-soft);
}
.spec-pills { display: flex; gap: 6px; flex-wrap: wrap; font-size: 10.5px; color: var(--muted); }
.spec-pills span {
  background: var(--surface); border: 1px solid var(--bezel);
  padding: 3px 7px; border-radius: var(--radius-xs);
}
.icon-showcase {
  background: var(--surface);
  border: 1px solid var(--bezel);
  border-radius: var(--radius-md);
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
}
.matrix-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.m-chip {
  display: flex; align-items: center; gap: 7px;
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-radius: var(--radius-sm);
  padding: 6px 7px;
}
.carts { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
.cart {
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  box-shadow: inset 0 1px 0 var(--bezel-hi);
  border-radius: var(--radius-md);
  padding: 14px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 10px;
}
.cart-top { display: flex; justify-content: space-between; align-items: center; }
.cart-title { font-size: 14px; font-weight: 700; color: var(--ink); }
.cart-desc { font-size: 11.5px; color: var(--ink-soft); line-height: 1.45; }
.cart-list {
  display: flex; flex-wrap: wrap; gap: 5px;
  padding-top: 9px; border-top: 1px solid var(--rule);
}
.repo-chip {
  font-size: 10.5px;
  padding: 2px 6px;
  border-radius: var(--radius-xs);
  background: var(--well);
  border: 1px solid var(--well-outline);
  color: var(--ink-soft);
}
"""
    carts = [
        ("01", "OPT", P["amber"]["bg"], M["OPT"], "Optics & Imaging", "Fotografía X100VI, control USB/PTP, visor RAW y modelos visuales.", ["fuji-ptp-android", "ozure", "rafaga", "sana-style-project"]),
        ("02", "DEV", P["lime"]["bg"], M["DEV"], "Hardware & IO", "ESP32, impresión térmica 1-bit, drivers y utilidades nativas.", ["mascota-esp32", "x5h-printer", "xiaomi-tv-debloat", "pengdol"]),
        ("03", "AGT", P["violet"]["bg"], M["AGT"], "AI & Agents", "Agentes, memoria persistente, voz VoIP, MCP y skills.", ["HanniPI", "HanniGram", "SqlServerMcp", "agent-skills"]),
        ("04", "ARC", P["coral"]["bg"], M["ARC"], "Systems & Archives", "Utilidades self-hosted, CLIs en Rust, archivo y web personal.", ["hantho", "kivotos", "kiku", "snapart", "alpefe.me"]),
    ]

    matrix_chips_html = "".join(
        f'<div class="m-chip">{matrix_svg_inline(pat, bg, 26)}'
        f'<div><div class="idx" style="font-size:11px">{code}</div>'
        f'<div style="font-size:9.5px;color:var(--muted)">{slot}</div></div></div>'
        for slot, code, bg, pat, _, _, _ in carts
    )

    carts_html = "".join(
        f'<div class="cart">'
        f'<div>'
        f'<div class="cart-top">'
        f'<span class="idx" style="font-size:11px;color:var(--muted)">SLOT {slot}</span>'
        f'<span class="pill-mineral" style="--pill-c:{bg}"><span class="pill-dot"></span>{code}</span>'
        f"</div>"
        f'<div style="display:flex;align-items:center;gap:9px;margin:10px 0 7px">'
        f'{matrix_svg_inline(pat, bg, 30)}'
        f'<div class="cart-title">{title}</div>'
        f"</div>"
        f'<p class="cart-desc">{desc}</p>'
        f"</div>"
        f'<div class="cart-list">' + "".join(f'<span class="repo-chip">{r}</span>' for r in repos) + "</div>"
        f"</div>"
        for slot, code, bg, pat, title, desc, repos in carts
    )

    body = f"""
<div class="canvas sheet grid-bg">
  <div class="hdr">
    <div>
      <span class="kicker">03 · TACTILE HARDWARE UI &amp; MATRIX 3×3 SYSTEM</span>
      <h2 class="pixel">Controles fresados y 4 líneas de producto</h2>
    </div>
    <span class="status" style="display:inline-flex;align-items:center;gap:7px;font-size:11.5px;color:var(--ink-soft)">
      <span class="led"></span><span>Radios concéntricos 3 / 4 / 6 / 8 / 10 px · rejilla 24 px</span>
    </span>
  </div>

  <div class="well tactile-bar">
    <div class="btn-showcase">
      <span class="kicker">ESTADOS TÁCTILES DE TECLA E INPUT EMPOTRADO</span>
      <div class="btn-row">
        <span class="btn-tactile">Default</span>
        <span class="btn-tactile btn-hover">Hover (-1px)</span>
        <span class="btn-tactile btn-active">Pressed (+1px)</span>
        <span class="btn-tactile btn-focus">Focus</span>
        <span class="btn-tactile btn-primary">Primaria AA+</span>
        <span class="btn-tactile btn-disabled">Disabled</span>
      </div>
      <div class="input-well">
        <span>filter: line:OPT status:online</span>
        <span class="idx" style="color:var(--accent-ink)">WELL INPUT · ⌘K</span>
      </div>
      <div class="spec-pills">
        <span>bezel 1px</span>
        <span>key-shadow 2–3px</span>
        <span>radius 4px / 6px / 10px</span>
        <span>accent-ink {L['accentInk']}</span>
        <span>led {L['led']}</span>
      </div>
    </div>

    <div class="icon-showcase">
      <span class="kicker">MATRIX 3×3 · FIRMA POR LÍNEA (ESTILO MONOME / AU NEON)</span>
      <div class="matrix-row">{matrix_chips_html}</div>
      <div style="font-size:11px;color:var(--ink-soft);line-height:1.45">
        Cada línea activa un patrón fijo en la matriz 3×3 con su tinta mineral. Incluye variantes monocromas y 1-bit para impresión térmica.
      </div>
    </div>
  </div>

  <div class="carts">{carts_html}</div>
</div>
"""
    return wrap_html(body, extra), 580


def render_one(browser: str, name: str, html: str, height: int) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_png = OUT_DIR / f"{name}.png"
    with tempfile.TemporaryDirectory() as td:
        html_path = Path(td) / f"{name}.html"
        raw_png = Path(td) / f"{name}.raw.png"
        html_path.write_text(html, encoding="utf-8")
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            f"--window-size=1200,{height + 60}",
            "--default-background-color=00000000",
            f"--screenshot={raw_png}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        img = Image.open(raw_png).convert("RGBA")
        bbox = img.getbbox()
        if bbox:
            img = img.crop(bbox)
        img.save(out_png, optimize=True)
    return out_png


def data_uri_png(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def graphics_html() -> tuple[str, int]:
    P = TOKENS["colors"]["pills"]
    extra = """
.sheet { padding: 24px 28px; }
.hdr {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 16px; padding-bottom: 10px; border-bottom: 1px solid var(--rule);
}
.hdr h2 { font-size: 24px; line-height: 1.25; }
.g-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; margin-bottom: 16px; }
.g-card {
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  border-radius: var(--radius-md);
  padding: 12px;
  display: flex; flex-direction: column; gap: 10px;
}
.g-head { display: flex; justify-content: space-between; align-items: center; }
.g-stage {
  display: grid; grid-template-columns: 1fr 1fr; gap: 8px;
}
.g-well {
  border-radius: var(--radius-sm);
  padding: 8px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px;
  border: 1px solid var(--well-outline);
  background: var(--well);
  box-shadow: var(--well-shadow);
}
.g-well img { width: 104px; height: 104px; image-rendering: pixelated; }
.g-well-label { font-size: 9.5px; color: var(--muted); }
.g-foot {
  display: flex; align-items: center; justify-content: space-between;
  padding-top: 8px; border-top: 1px solid var(--rule);
  font-size: 11px; color: var(--ink-soft);
}
.icon-box {
  display: inline-flex; align-items: center; gap: 6px;
}
.icon-box svg { width: 16px; height: 16px; image-rendering: pixelated; display: block; }
.thermal-strip {
  padding: 12px 16px;
  display: flex; align-items: center; justify-content: space-between; gap: 16px;
}
.thermal-items { display: flex; align-items: center; gap: 12px; }
.thermal-tile {
  background: #ffffff;
  border: 1px solid var(--rule-strong);
  border-radius: var(--radius-xs);
  padding: 6px;
  display: inline-flex; align-items: center; gap: 8px;
}
.thermal-tile img { width: 52px; height: 52px; image-rendering: pixelated; display: block; }
.thermal-tile svg { width: 16px; height: 16px; image-rendering: pixelated; display: block; }
"""
    specs = [
        ("OPT", "amber", "X100VI CAD", "Cámara telemétrica"),
        ("DEV", "lime", "ESP32 + OLED", "Módulo explosionado"),
        ("AGT", "violet", "Matrix 3×3", "Núcleo isométrico"),
        ("ARC", "coral", "Rack 2U", "Torre modular"),
    ]
    cards_html = []
    thermal_html = []
    for code, pill_key, short_name, caption in specs:
        low = code.lower()
        p_bg = P[pill_key]["bg"]
        img_l = data_uri_png(ROOT / "assets" / "3d" / f"{low}-light.png")
        img_d = data_uri_png(ROOT / "assets" / "3d" / f"{low}-dark.png")
        img_t = data_uri_png(ROOT / "assets" / "3d" / f"{low}-thermal.png")
        icon_l = (ROOT / "assets" / "icons-16" / f"icon-{low}-light.svg").read_text(encoding="utf-8")
        icon_1b = (ROOT / "assets" / "icons-16" / f"icon-{low}-1bit.svg").read_text(encoding="utf-8")

        cards_html.append(
            f'<div class="g-card">'
            f'<div class="g-head">'
            f'<span class="pill-mineral" style="--pill-c:{p_bg}"><span class="pill-dot"></span>{code}</span>'
            f'<span class="idx" style="font-size:10.5px;color:var(--muted)">{short_name}</span>'
            f"</div>"
            f'<div class="g-stage">'
            f'<div class="g-well"><img src="{img_l}" alt="{code} light"><span class="g-well-label idx">PUTTY</span></div>'
            f'<div class="g-well dark-scope"><img src="{img_d}" alt="{code} dark"><span class="g-well-label idx">CHARCOAL</span></div>'
            f"</div>"
            f'<div class="g-foot">'
            f'<span class="icon-box">{icon_l}<span>{caption}</span></span>'
            f'<span class="idx" style="font-size:10px;color:var(--accent-ink)">16² + 144²</span>'
            f"</div>"
            f"</div>"
        )
        thermal_html.append(
            f'<div class="thermal-tile">'
            f'<img src="{img_t}" alt="{code} thermal">'
            f'<div>{icon_1b}<div class="idx" style="font-size:10px;color:#1e1f1c;margin-top:4px">{code}</div></div>'
            f"</div>"
        )

    body = f"""
<div class="canvas sheet grid-bg">
  <div class="hdr">
    <div>
      <span class="kicker">04 · ORTHOGRAPHIC 3D &amp; 1-BIT BITMAP GRAPHICS</span>
      <h2 class="pixel">3D ortográfico Bayer 4×4 + iconos 16×16</h2>
    </div>
    <span class="key"><span class="idx">BICROMO + ACENTO</span><span>Dither limpio · 0% ruido en rosa</span></span>
  </div>

  <div class="g-grid">{"".join(cards_html)}</div>

  <div class="well thermal-strip">
    <div>
      <div class="kicker">SALIDA 1-BIT PURO · ATKINSON DITHERING (X5H TÉRMICA / ESP32 OLED)</div>
      <div style="font-size:11.5px;color:var(--ink-soft);margin-top:4px;max-width:520px;line-height:1.45">
        Difusión Atkinson (75% del error) para evitar empastado térmico y mantener blancos limpios. Generación determinista sin dependencias pesadas vía <code>scripts/render_3d_assets.py</code>.
      </div>
    </div>
    <div class="thermal-items">{"".join(thermal_html)}</div>
  </div>
</div>
"""
    return wrap_html(body, extra), 470


def main() -> int:
    browser = find_browser()
    specimens = [
        ("hero", *hero_html()),
        ("palette", *palette_html()),
        ("typography", *typography_html()),
        ("components", *components_html()),
        ("graphics", *graphics_html()),
    ]
    for name, html, height in specimens:
        path = render_one(browser, name, html, height)
        im = Image.open(path)
        print(f"rendered {path.relative_to(ROOT)} ({im.width}x{im.height}, {path.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
