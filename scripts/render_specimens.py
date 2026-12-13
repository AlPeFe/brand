#!/usr/bin/env python3
"""Render high-DPI PNG brand specimens from real tokens.css and local .woff2 fonts."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "assets" / "specimens"
FONTS_DIR = ROOT / "assets" / "fonts"
TOKENS_CSS = (ROOT / "tokens" / "tokens.css").read_text(encoding="utf-8")


def find_browser() -> str:
    for candidate in ("chromium", "google-chrome", "chromium-browser"):
        found = shutil.which(candidate)
        if found:
            return found
    raise RuntimeError("No se encontró chromium/google-chrome en PATH")


BASE_CSS = (
    TOKENS_CSS.replace("../assets/fonts/", f"file://{FONTS_DIR}/")
    + """
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  background: transparent;
  font-family: var(--font-mono);
  font-variant-ligatures: none;
  -webkit-font-smoothing: antialiased;
  color: var(--ink);
}
code, pre { font-variant-ligatures: normal; }
.canvas {
  width: 1200px;
  overflow: hidden;
  border-radius: 16px;
  border: 1px solid rgba(28, 29, 26, 0.22);
  background: var(--bg);
}
.grid-bg {
  background-color: var(--band-bg);
  background-image:
    linear-gradient(to right, var(--grid-line) 1px, transparent 1px),
    linear-gradient(to bottom, var(--grid-line) 1px, transparent 1px);
  background-size: 20px 20px;
}
.pixel { font-family: var(--font-display); font-weight: 400; letter-spacing: 0.01em; }
.kicker {
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 75%;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  font-size: 12px;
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
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--led);
  box-shadow: 0 0 6px var(--led);
  vertical-align: middle;
}
.pill {
  display: inline-flex;
  align-items: center;
  padding: 3px 8px;
  border-radius: 4px;
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 75%;
  font-size: 11px;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  line-height: 1.1;
}
.key {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 7px 12px;
  border-radius: 6px;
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
  box-shadow: inset 0 1px 0 var(--well-border);
  border-radius: 12px;
}
.dark-scope {
  --bg: #161715;
  --band-bg: #111210;
  --surface: #20221e;
  --tile-bg: #1d1f1c;
  --key-shadow: #0a0b09;
  --ink: #e8e9e3;
  --ink-soft: #b6b8b0;
  --muted: #82857c;
  --accent: #5aa2ff;
  --led: #49d18e;
  --danger: #f25f3a;
  --grid-line: rgba(235, 236, 230, 0.055);
  --well: rgba(34, 36, 32, 0.78);
  --well-border: rgba(255, 255, 255, 0.08);
  --well-outline: rgba(235, 236, 230, 0.14);
  --bezel: rgba(235, 236, 230, 0.15);
  --bezel-hi: rgba(255, 255, 255, 0.07);
  --tile-border: rgba(235, 236, 230, 0.14);
  --rule: rgba(235, 236, 230, 0.12);
  --pill-ink-bg: #e8e9e3;
  --pill-ink-ink: #141513;
  color: var(--ink);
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
    extra = """
.hero {
  display: grid;
  grid-template-columns: 1fr 14px 1fr;
  height: 360px;
}
.deck {
  padding: 28px 34px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  position: relative;
}
.hinge {
  background: linear-gradient(90deg, #b5b7ae 0%, #7d8077 48%, #2a2c28 52%, #0a0b09 100%);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  padding: 20px 0;
}
.hinge-tag {
  font-family: var(--font-mono);
  font-weight: 700;
  font-stretch: 62.5%;
  font-size: 10px;
  color: #e8e9e3;
  background: rgba(20, 21, 19, 0.72);
  padding: 3px 2px;
  border-radius: 3px;
}
.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 12px;
  color: var(--muted);
  border-bottom: 1px solid var(--rule);
  padding-bottom: 10px;
}
.status { display: inline-flex; align-items: center; gap: 7px; color: var(--ink-soft); }
.title-block { margin: 16px 0; }
.brand-title { font-size: 42px; line-height: 1.15; color: var(--ink); margin-bottom: 10px; }
.brand-sub { font-size: 13px; color: var(--ink-soft); line-height: 1.5; max-width: 470px; }
.mode-tag {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 4px 10px;
  border-radius: 5px;
  background: var(--well);
  border: 1px solid var(--well-outline);
  font-size: 11px;
  color: var(--ink-soft);
  margin-bottom: 14px;
}
.swatch-dot {
  width: 10px; height: 10px; border-radius: 3px;
  border: 1px solid var(--bezel);
}
.key-row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
.key-focus {
  border-color: var(--accent);
  box-shadow: 0 0 0 2px color-mix(in srgb, var(--accent) 28%, transparent), inset 0 1px 0 var(--bezel-hi);
}
"""
    body = """
<div class="canvas hero">
  <section class="deck grid-bg">
    <div class="topbar">
      <span class="idx">42.8°N · BRAND SYSTEM</span>
      <span class="status"><span class="led"></span><span class="idx">ONLINE</span></span>
    </div>
    <div class="title-block">
      <div class="mode-tag">
        <span class="swatch-dot" style="background:#d9dad3"></span>
        <span>PUTTY STONE · #D9DAD3</span>
      </div>
      <h1 class="pixel brand-title">alpefe / polaper</h1>
      <p class="brand-sub">Calma Japandi mate + interfaz táctil NDS/3DS. Identidad visual, tokens y fuentes locales para todos los productos.</p>
    </div>
    <div class="key-row">
      <span class="key key-focus"><span class="pill" style="background:#f4d35e;color:#1c190c">OPT</span><span class="pixel">Optics</span></span>
      <span class="key"><span class="pill" style="background:#a3e67a;color:#111f0a">DEV</span><span class="pixel">Hardware</span></span>
      <span class="key"><span class="pill" style="background:#c6b5ff;color:#171029">AGT</span><span class="pixel">Agents</span></span>
      <span class="key"><span class="pill" style="background:#f58a6c;color:#1c0f0c">ARC</span><span class="pixel">Systems</span></span>
    </div>
  </section>

  <div class="hinge">
    <span class="hinge-tag">L</span>
    <span class="hinge-tag">R</span>
  </div>

  <section class="deck grid-bg dark-scope">
    <div class="topbar">
      <span class="idx">ARK PIXEL 12PX + OPENMONO</span>
      <span class="status"><span class="led"></span><span class="idx">SIL OFL 1.1</span></span>
    </div>
    <div class="title-block">
      <div class="mode-tag">
        <span class="swatch-dot" style="background:#161715"></span>
        <span>ANODIZED CHARCOAL · #161715</span>
      </div>
      <h1 class="pixel brand-title">alpefe / polaper</h1>
      <p class="brand-sub">Cero marketing, cero Google Fonts, cero colores puros. Ingeniería práctica en .NET, Rust, IA, hardware y fotografía.</p>
    </div>
    <div class="key-row">
      <span class="key"><span class="idx" style="color:var(--accent)">FOCUS</span><span>#5AA2FF</span></span>
      <span class="key"><span class="led"></span><span>#49D18E</span></span>
      <span class="key"><span class="idx" style="color:var(--muted)">SUBSET</span><span>12 KB</span></span>
      <span class="key"><span class="idx" style="color:var(--muted)">ZERO CDN</span><span>WOFF2</span></span>
    </div>
  </section>
</div>
"""
    return wrap_html(body, extra), 360


def palette_html() -> tuple[str, int]:
    extra = """
.sheet { padding: 26px 28px; background: var(--bg); }
.hdr {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 18px; padding-bottom: 10px; border-bottom: 1px solid var(--rule);
}
.hdr h2 { font-size: 20px; }
.no-pure {
  font-size: 11px; color: var(--ink-soft); background: var(--surface);
  border: 1px solid var(--bezel); border-radius: 5px; padding: 4px 10px;
}
.no-pure b { color: #f25f3a; }
.themes { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 18px; }
.theme-card {
  border-radius: 13px;
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  padding: 18px;
  background: var(--bg);
}
.theme-hdr {
  display: flex; justify-content: space-between; align-items: center;
  margin-bottom: 14px;
}
.theme-title { font-size: 16px; color: var(--ink); }
.swatch-grid { display: grid; grid-template-columns: repeat(5, 1fr); gap: 8px; }
.sw {
  background: var(--surface);
  border: 1px solid var(--bezel);
  border-radius: 8px;
  overflow: hidden;
}
.sw-color { height: 42px; border-bottom: 1px solid var(--bezel); }
.sw-meta { padding: 6px 7px; }
.sw-tok { font-size: 10px; font-weight: 700; color: var(--ink); display: block; white-space: nowrap; }
.sw-hex { font-size: 10px; color: var(--muted); display: block; margin-top: 2px; }
.pills-tray { padding: 16px 18px; }
.pills-grid { display: grid; grid-template-columns: repeat(7, 1fr); gap: 10px; margin-top: 12px; }
.pill-card {
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 2px solid var(--key-shadow);
  border-radius: 9px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  gap: 7px;
}
.pill-sample {
  display: inline-flex; justify-content: center; align-items: center;
  padding: 5px 8px; border-radius: 5px;
  font-weight: 700; font-stretch: 75%; font-size: 12px; letter-spacing: 0.06em;
  text-transform: uppercase;
}
.pill-hex { font-size: 10px; color: var(--muted); line-height: 1.35; }
.pill-dom { font-size: 10.5px; color: var(--ink-soft); line-height: 1.3; }
"""
    light_swatches = [
        ("--bg", "#D9DAD3"),
        ("--band-bg", "#D3D4CD"),
        ("--surface", "#F4F4EF"),
        ("--tile-bg", "#F6F6F2"),
        ("--key-shadow", "#B5B7AE"),
        ("--ink", "#1E1F1C"),
        ("--ink-soft", "#43453F"),
        ("--muted", "#676962"),
        ("--accent", "#2B7DE9"),
        ("--led", "#2AA36B"),
    ]
    dark_swatches = [
        ("--bg", "#161715"),
        ("--band-bg", "#111210"),
        ("--surface", "#20221E"),
        ("--tile-bg", "#1D1F1C"),
        ("--key-shadow", "#0A0B09"),
        ("--ink", "#E8E9E3"),
        ("--ink-soft", "#B6B8B0"),
        ("--muted", "#82857C"),
        ("--accent", "#5AA2FF"),
        ("--led", "#49D18E"),
    ]
    pills = [
        ("AMBER", "#F4D35E", "#1C190C", "Óptica, cámara, Kotlin, Python"),
        ("CORAL", "#F58A6C", "#1C0F0C", "Rust, CLI, utilidades"),
        ("LIME", "#A3E67A", "#111F0A", "Hardware, ESP32, nativo"),
        ("SKY", "#8CC8FF", "#0B1929", "Privados, drivers, infra"),
        ("TEAL", "#7EE0C6", "#0A1F1A", ".NET / C#, datos, memoria"),
        ("VIOLET", "#C6B5FF", "#171029", "IA, PyTorch, LoRA, MCP"),
        ("INK", "#262823", "#F4F5F0", "Toolkits, shell, skills"),
    ]

    def render_swatches(items: list[tuple[str, str]]) -> str:
        return "".join(
            f'<div class="sw"><div class="sw-color" style="background:{hx}"></div>'
            f'<div class="sw-meta"><span class="sw-tok">{tok}</span><span class="sw-hex">{hx}</span></div></div>'
            for tok, hx in items
        )

    pills_html = "".join(
        f'<div class="pill-card">'
        f'<span class="pill-sample" style="background:{bg};color:{ink}">{name}</span>'
        f'<div class="pill-hex">bg {bg}<br>ink {ink}</div>'
        f'<div class="pill-dom">{dom}</div>'
        f"</div>"
        for name, bg, ink, dom in pills
    )

    body = f"""
<div class="canvas sheet grid-bg">
  <div class="hdr">
    <div>
      <span class="kicker">01 · COLOR SYSTEM</span>
      <h2 class="pixel">Superficies mate + color funcional</h2>
    </div>
    <div class="no-pure"><b>✕</b> Nunca fondos #FFFFFF ni #000000 · Danger <b>#F25F3A</b></div>
  </div>

  <div class="themes">
    <div class="theme-card">
      <div class="theme-hdr">
        <span class="pixel theme-title">Putty Stone</span>
        <span class="idx" style="color:var(--muted)">LIGHT MODE DEFAULT</span>
      </div>
      <div class="swatch-grid">{render_swatches(light_swatches)}</div>
    </div>

    <div class="theme-card dark-scope">
      <div class="theme-hdr">
        <span class="pixel theme-title">Anodized Charcoal</span>
        <span class="idx" style="color:var(--muted)">DARK MODE · PREFERS-COLOR-SCHEME</span>
      </div>
      <div class="swatch-grid">{render_swatches(dark_swatches)}</div>
    </div>
  </div>

  <div class="well pills-tray">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <span class="kicker">MICRO-PILLS DE DOMINIO / STACK (ÚNICO COLOR REPETIDO)</span>
      <span class="idx" style="font-size:11px;color:var(--muted)">OPENMONO CONDENSEDBOLD · 75%</span>
    </div>
    <div class="pills-grid">{pills_html}</div>
  </div>
</div>
"""
    return wrap_html(body, extra), 525


def typography_html() -> tuple[str, int]:
    extra = """
.sheet { padding: 26px 28px; }
.hdr {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 18px; padding-bottom: 10px; border-bottom: 1px solid var(--rule);
}
.hdr h2 { font-size: 20px; }
.cols { display: grid; grid-template-columns: 1.05fr 1fr; gap: 18px; }
.panel {
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  border-radius: 13px;
  padding: 20px 22px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 14px;
}
.panel-top {
  display: flex; justify-content: space-between; align-items: center;
  border-bottom: 1px solid var(--rule); padding-bottom: 10px;
}
.big-pixel { font-size: 36px; line-height: 1.2; color: var(--ink); }
.glyphs {
  background: var(--well);
  border: 1px solid var(--well-outline);
  border-radius: 8px;
  padding: 12px 14px;
  font-size: 16px;
  line-height: 1.5;
  color: var(--ink-soft);
}
.role-row {
  display: grid; grid-template-columns: 150px 1fr; gap: 10px; align-items: baseline;
  padding: 8px 0; border-bottom: 1px solid var(--rule);
}
.role-row:last-child { border-bottom: none; padding-bottom: 0; }
.role-label { font-size: 10.5px; color: var(--muted); }
.sample-reg { font-size: 13.5px; font-weight: 400; color: var(--ink); line-height: 1.45; }
.sample-bold { font-size: 13.5px; font-weight: 700; color: var(--ink); }
.sample-cond { font-size: 13px; font-weight: 700; font-stretch: 75%; letter-spacing: 0.08em; text-transform: uppercase; color: var(--ink); }
.sample-xcond { font-size: 19px; font-weight: 700; font-stretch: 62.5%; letter-spacing: 0.06em; color: var(--ink); white-space: nowrap; }
.code-chip {
  background: #161715; color: #e8e9e3;
  border-radius: 8px; padding: 10px 14px; font-size: 12.5px;
  border: 1px solid rgba(28, 29, 26, 0.25);
  display: flex; justify-content: space-between; align-items: center;
}
"""
    body = """
<div class="canvas sheet grid-bg">
  <div class="hdr">
    <div>
      <span class="kicker">02 · SELF-HOSTED TYPOGRAPHY</span>
      <h2 class="pixel">Ark Pixel 12px + OpenMono (0 KB CDN)</h2>
    </div>
    <span class="key"><span class="idx">WOFF2 LOCAL</span><span>font-display: swap · SIL OFL 1.1</span></span>
  </div>

  <div class="cols">
    <div class="panel">
      <div class="panel-top">
        <span class="kicker">DISPLAY · UI · CARTUCHOS</span>
        <span class="pill" style="background:#f4d35e;color:#1c190c">~12 KB SUBSET</span>
      </div>
      <div class="pixel big-pixel">Ark Pixel 12px<br>alpefe / 42.8°N</div>
      <div class="pixel glyphs">
        ABCDEFGHIJKLMNÑOPQRSTUVWXYZ<br>
        abcdefghijklmnñopqrstuvwxyz 0123456789<br>
        ← ↑ → ↓ ■ ▲ ● ◆ あいう カタカナ
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <span class="key"><span class="pixel">Proyectos</span></span>
        <span class="key"><span class="pixel">Fotos</span></span>
        <span class="key" style="border-color:var(--accent)"><span class="pixel">SLOT 01</span></span>
        <span class="key"><span class="pixel">GitHub →</span></span>
      </div>
    </div>

    <div class="panel">
      <div class="panel-top">
        <span class="kicker">CUERPO · CÓDIGO · KICKERS · ÍNDICES</span>
        <span class="pill" style="background:#262823;color:#f4f5f0">OPENMONO ×5</span>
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
        <span class="idx" style="color:#49d18e">LOCAL</span>
      </div>
    </div>
  </div>
</div>
"""
    return wrap_html(body, extra), 445


def components_html() -> tuple[str, int]:
    extra = """
.sheet { padding: 26px 28px; }
.hdr {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 16px; padding-bottom: 10px; border-bottom: 1px solid var(--rule);
}
.hdr h2 { font-size: 20px; }
.tactile-bar {
  padding: 16px 18px;
  display: grid;
  grid-template-columns: 1.35fr 1fr;
  gap: 16px;
  margin-bottom: 18px;
}
.btn-showcase { display: flex; flex-direction: column; gap: 10px; }
.btn-row { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
.btn-tactile {
  padding: 8px 14px;
  border-radius: 6px;
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 2px solid var(--key-shadow);
  box-shadow: inset 0 1px 0 var(--bezel-hi);
  font-size: 13px;
  color: var(--ink);
}
.btn-hover { transform: translateY(-2px); border-bottom-width: 3px; }
.btn-active { transform: translateY(1px); border-bottom-width: 1px; background: var(--surface); }
.btn-focus {
  border-color: var(--accent);
  box-shadow: 0 0 0 2px color-mix(in srgb, var(--accent) 28%, transparent);
}
.btn-primary {
  background: var(--accent); color: #f6f6f2; border-color: #1e5fb8; border-bottom: 2px solid #16488d;
}
.spec-pills { display: flex; gap: 8px; flex-wrap: wrap; font-size: 11px; color: var(--muted); }
.spec-pills span {
  background: var(--surface); border: 1px solid var(--bezel);
  padding: 3px 8px; border-radius: 5px;
}
.icon-showcase {
  background: var(--surface);
  border: 1px solid var(--bezel);
  border-radius: 10px;
  padding: 12px 14px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 8px;
}
.icon-row { display: flex; gap: 12px; align-items: center; }
.app-icon {
  width: 44px; height: 44px; border-radius: 11px;
  display: flex; align-items: center; justify-content: center;
  border: 1px solid rgba(28, 29, 26, 0.16);
  border-bottom: 2px solid rgba(28, 29, 26, 0.28);
}
.carts { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.cart {
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  box-shadow: inset 0 1px 0 var(--bezel-hi);
  border-radius: 13px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 12px;
}
.cart-top { display: flex; justify-content: space-between; align-items: center; }
.cart-title { font-size: 16px; color: var(--ink); margin-top: 2px; }
.cart-desc { font-size: 11.5px; color: var(--ink-soft); line-height: 1.45; }
.cart-list {
  display: flex; flex-wrap: wrap; gap: 5px;
  padding-top: 10px; border-top: 1px solid var(--rule);
}
.repo-chip {
  font-size: 10.5px;
  padding: 2px 6px;
  border-radius: 4px;
  background: var(--well);
  border: 1px solid var(--well-outline);
  color: var(--ink-soft);
}
"""
    svg_camera = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1c190c" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="13" rx="2"/><circle cx="12" cy="12.5" r="3.5"/><path d="M8 6l1.5-2h5L16 6"/></svg>'
    svg_chip = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#111f0a" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="7" width="10" height="10" rx="2"/><path d="M9 3v4M15 3v4M9 17v4M15 17v4M3 9h4M3 15h4M17 9h4M17 15h4"/></svg>'
    svg_agent = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#171029" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M12 3v6M12 15v6M3 12h6M15 12h6"/><circle cx="12" cy="3" r="1.5"/><circle cx="21" cy="12" r="1.5"/></svg>'
    svg_box = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1c0f0c" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><circle cx="8" cy="7" r="0.8" fill="#1c0f0c"/><circle cx="8" cy="17" r="0.8" fill="#1c0f0c"/></svg>'

    carts = [
        ("01", "OPT", "#f4d35e", "#1c190c", svg_camera, "Optics & Imaging", "Fotografía, control USB/PTP, visor RAW y modelos visuales.", ["fuji-ptp-android", "ozure", "rafaga", "sana-style-project"]),
        ("02", "DEV", "#a3e67a", "#111f0a", svg_chip, "Hardware & IO", "Dispositivos pequeños, drivers térmicos y utilidades nativas.", ["mascota-esp32", "x5h-printer", "xiaomi-tv-debloat", "pengdol"]),
        ("03", "AGT", "#c6b5ff", "#171029", svg_agent, "AI & Agents", "Agentes, memoria persistente, voz VoIP, MCP y skills.", ["HanniPI", "HanniGram", "SqlServerMcp", "agent-skills"]),
        ("04", "ARC", "#f58a6c", "#1c0f0c", svg_box, "Systems & Archives", "Utilidades self-hosted, archivo, gestión y web personal.", ["hantho", "kivotos", "kiku", "snapart", "alpefe.me"]),
    ]

    carts_html = "".join(
        f'<div class="cart">'
        f'<div>'
        f'<div class="cart-top">'
        f'<span class="idx" style="font-size:12px;color:var(--muted)">SLOT {slot}</span>'
        f'<span class="pill" style="background:{bg};color:{ink}">{code}</span>'
        f"</div>"
        f'<div style="display:flex;align-items:center;gap:10px;margin:10px 0 8px">'
        f'<div class="app-icon" style="width:36px;height:36px;border-radius:9px;background:{bg}">{svg}</div>'
        f'<div class="pixel cart-title">{title}</div>'
        f"</div>"
        f'<p class="cart-desc">{desc}</p>'
        f"</div>"
        f'<div class="cart-list">' + "".join(f'<span class="repo-chip">{r}</span>' for r in repos) + "</div>"
        f"</div>"
        for slot, code, bg, ink, svg, title, desc, repos in carts
    )

    body = f"""
<div class="canvas sheet grid-bg">
  <div class="hdr">
    <div>
      <span class="kicker">03 · TACTILE UI &amp; PRODUCT ARCHITECTURE</span>
      <h2 class="pixel">Controles NDS/3DS y 4 líneas de producto</h2>
    </div>
    <span class="status" style="display:inline-flex;align-items:center;gap:7px;font-size:12px;color:var(--ink-soft)">
      <span class="led"></span><span>Sin prefijos forzados · nombre propio + línea</span>
    </span>
  </div>

  <div class="well tactile-bar">
    <div class="btn-showcase">
      <span class="kicker">ESTADOS TÁCTILES DE TECLA / BOTÓN</span>
      <div class="btn-row">
        <span class="btn-tactile pixel">Default</span>
        <span class="btn-tactile btn-hover pixel">Hover (-2px)</span>
        <span class="btn-tactile btn-active pixel">Pressed (+1px)</span>
        <span class="btn-tactile btn-focus pixel">Focus 3DS</span>
        <span class="btn-tactile btn-primary pixel">Acción primaria</span>
      </div>
      <div class="spec-pills">
        <span>bezel 1px</span>
        <span>key-shadow 2–3px</span>
        <span>radius 6px / 13px</span>
        <span>ring #2B7DE9</span>
        <span>led #2AA36B</span>
      </div>
    </div>

    <div class="icon-showcase">
      <span class="kicker">ICONOS DE PRODUCTO · STROKE 1.8–2 · SIN DEGRADADOS</span>
      <div class="icon-row">
        <div class="app-icon" style="background:#f4d35e">{svg_camera}</div>
        <div class="app-icon" style="background:#a3e67a">{svg_chip}</div>
        <div class="app-icon" style="background:#c6b5ff">{svg_agent}</div>
        <div class="app-icon" style="background:#f58a6c">{svg_box}</div>
        <div style="font-size:11px;color:var(--ink-soft);line-height:1.4">
          Cuadrado redondeado<br>Paleta micro-pills<br>Alto contraste
        </div>
      </div>
    </div>
  </div>

  <div class="carts">{carts_html}</div>
</div>
"""
    return wrap_html(body, extra), 560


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
            f"--window-size=1200,{height + 40}",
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


def main() -> int:
    browser = find_browser()
    specimens = [
        ("hero", *hero_html()),
        ("palette", *palette_html()),
        ("typography", *typography_html()),
        ("components", *components_html()),
    ]
    for name, html, height in specimens:
        path = render_one(browser, name, html, height)
        im = Image.open(path)
        print(f"rendered {path.relative_to(ROOT)} ({im.width}x{im.height}, {path.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
