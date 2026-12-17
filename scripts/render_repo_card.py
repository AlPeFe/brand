#!/usr/bin/env python3
"""Generate 1200x630 (2x HiDPI) Open Graph / GitHub repository header cards from AlPeFe/brand tokens."""

from __future__ import annotations

import argparse
import base64
import html as html_lib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
TOKENS = json.loads((ROOT / "tokens" / "tokens.json").read_text(encoding="utf-8"))
TOKENS_CSS = (ROOT / "tokens" / "tokens.css").read_text(encoding="utf-8")
FONTS_DIR = ROOT / "assets" / "fonts"


def find_browser() -> str:
    for candidate in ("chromium", "google-chrome", "chromium-browser"):
        found = shutil.which(candidate)
        if found:
            return found
    raise RuntimeError("No se encontró chromium/google-chrome en PATH")


def data_uri_png(path: Path) -> str:
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{b64}"


def render_card(line: str, name: str, desc: str, meta: str, theme: str, out: Path) -> Path:
    line_u = line.upper()
    line_l = line.lower()
    line_map = {item["code"]: item for item in TOKENS["productLines"]}
    if line_u not in line_map:
        raise ValueError(f"Línea desconocida: {line}. Usa OPT, DEV, AGT o ARC.")

    pill_key = line_map[line_u]["pill"]
    pill_bg = TOKENS["colors"]["pills"][pill_key]["bg"]
    line_title = line_map[line_u]["name"]

    asset_3d = ROOT / "assets" / "3d" / f"{line_l}-{theme}.png"
    icon_16 = (ROOT / "assets" / "icons-16" / f"icon-{line_l}-{theme}.svg").read_text(encoding="utf-8")
    matrix_svg = (ROOT / "assets" / "matrix" / f"matrix-{line_l}.svg").read_text(encoding="utf-8")
    if not asset_3d.exists():
        raise FileNotFoundError(f"Falta {asset_3d}. Ejecuta primero: python3 scripts/render_3d_assets.py")

    css_fonts = TOKENS_CSS.replace("../assets/fonts/", f"file://{FONTS_DIR}/")
    root_attr = 'data-theme="dark"' if theme == "dark" else 'data-theme="light"'

    doc = f"""<!doctype html>
<html lang="es" {root_attr}>
<head>
<meta charset="utf-8">
<style>
{css_fonts}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1200px;
  height: 630px;
  overflow: hidden;
  font-family: var(--font-mono);
  font-variant-ligatures: none;
  font-variant-numeric: tabular-nums;
  background-color: var(--band-bg);
  background-image:
    linear-gradient(to right, var(--grid-line) 1px, transparent 1px),
    linear-gradient(to bottom, var(--grid-line) 1px, transparent 1px);
  background-size: var(--grid-cell) var(--grid-cell);
  color: var(--ink);
}}
.frame {{
  width: 1200px;
  height: 630px;
  padding: 36px 44px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}}
.topbar {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-bottom: 16px;
  border-bottom: 1px solid var(--rule);
  font-size: 13px;
}}
.lockup {{
  display: inline-flex;
  align-items: center;
  gap: 12px;
}}
.lockup svg {{ width: 28px; height: 28px; display: block; }}
.idx {{
  font-weight: 700;
  font-stretch: 62.5%;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}}
.kicker {{
  font-weight: 700;
  font-stretch: 75%;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  font-size: 12px;
  color: var(--muted);
}}
.led-wrap {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: var(--ink-soft);
}}
.led {{
  width: 9px; height: 9px; border-radius: 9999px;
  background: var(--led);
  box-shadow: 0 0 0 3px color-mix(in srgb, var(--led) 22%, transparent);
}}
.main {{
  display: grid;
  grid-template-columns: 1.25fr 0.95fr;
  gap: 32px;
  align-items: stretch;
  flex: 1;
  margin: 26px 0;
}}
.info {{
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 26px 28px;
  background: var(--tile-bg);
  border: 1px solid var(--bezel);
  border-bottom: 3px solid var(--key-shadow);
  border-radius: var(--radius-lg);
  box-shadow: inset 0 1px 0 var(--bezel-hi);
}}
.pill-row {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}}
.pill-mineral {{
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 5px 10px;
  border-radius: var(--radius-xs);
  font-weight: 700;
  font-stretch: 75%;
  font-size: 12px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  border: 1px solid var(--bezel);
  background: color-mix(in srgb, {pill_bg} 18%, var(--surface));
  color: var(--ink);
}}
.pill-dot {{
  width: 7px; height: 7px; border-radius: 1px; background: {pill_bg};
}}
.icon16 {{ width: 24px; height: 24px; }}
.icon16 svg {{ width: 24px; height: 24px; image-rendering: pixelated; }}
.repo-title {{
  font-family: var(--font-display);
  font-weight: 400;
  font-synthesis: none;
  font-size: 48px;
  line-height: 1.15;
  color: var(--ink);
  margin: 18px 0 12px;
  word-break: break-word;
}}
.repo-desc {{
  font-size: 16px;
  line-height: 1.55;
  color: var(--ink-soft);
  max-width: 44ch;
}}
.meta-bar {{
  padding-top: 14px;
  border-top: 1px solid var(--rule);
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 12px;
  color: var(--muted);
}}
.stage-well {{
  background: var(--well);
  border: 1px solid var(--well-outline);
  box-shadow: var(--well-shadow);
  border-radius: var(--radius-lg);
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}}
.stage-well img {{
  width: 312px;
  height: 312px;
  image-rendering: pixelated;
}}
.cad-tl, .cad-br {{
  position: absolute;
  font-size: 11px;
  color: var(--muted);
}}
.cad-tl {{ top: 14px; left: 16px; }}
.cad-br {{ bottom: 14px; right: 16px; color: var(--accent-ink); }}
.footer {{
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 12px;
  color: var(--muted);
  border-top: 1px solid var(--rule);
  padding-top: 12px;
}}
</style>
</head>
<body>
<div class="frame">
  <div class="topbar">
    <span class="lockup">{matrix_svg}<span class="idx" style="color:var(--ink)">alpefe / polaper</span><span style="color:var(--muted)">//</span><span class="idx" style="color:var(--accent-ink)">{line_u} · {html_lib.escape(line_title)}</span></span>
    <span class="led-wrap"><span class="led"></span><span class="idx">42.8°N · BAYER 4×4 ORTHO</span></span>
  </div>

  <div class="main">
    <div class="info">
      <div>
        <div class="pill-row">
          <span class="pill-mineral"><span class="pill-dot"></span>{line_u} · {html_lib.escape(line_title)}</span>
          <span class="icon16">{icon_16}</span>
        </div>
        <h1 class="repo-title">{html_lib.escape(name)}</h1>
        <p class="repo-desc">{html_lib.escape(desc)}</p>
      </div>
      <div class="meta-bar">
        <span class="kicker">{html_lib.escape(meta or f"ALPEFE/{name.upper()}")}</span>
        <span class="idx" style="color:var(--accent-ink)">GRID 24PX</span>
      </div>
    </div>

    <div class="stage-well">
      <span class="cad-tl idx">ORTHO -36° / +28°</span>
      <img src="{data_uri_png(asset_3d)}" alt="{line_u} 3D orthographic render" />
      <span class="cad-br idx">FIG. {line_u} · 144² BAYER</span>
    </div>
  </div>

  <div class="footer">
    <span>github.com/AlPeFe/{html_lib.escape(name)}</span>
    <span class="idx">PUTTY / CHARCOAL · BRAND v{TOKENS['version']}</span>
  </div>
</div>
</body>
</html>
"""
    browser = find_browser()
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        html_path = Path(td) / "card.html"
        html_path.write_text(doc, encoding="utf-8")
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=2",
            "--window-size=1200,630",
            f"--screenshot={out}",
            html_path.as_uri(),
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    im = Image.open(out)
    print(f"rendered {out} ({im.width}x{im.height}, {out.stat().st_size // 1024} KB)")
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Render 1200x630 repo/OG header card using AlPeFe/brand tokens.")
    parser.add_argument("--line", required=True, choices=["OPT", "DEV", "AGT", "ARC", "opt", "dev", "agt", "arc"])
    parser.add_argument("--name", required=True, help="Repository or project name")
    parser.add_argument("--desc", required=True, help="Single factual sentence describing what it does")
    parser.add_argument("--meta", default="", help="Optional compact metadata strip (e.g. 'RUST · CLI · LINUX')")
    parser.add_argument("--theme", default="dark", choices=["light", "dark"])
    parser.add_argument("--out", required=True, help="Output PNG path")
    args = parser.parse_args()

    render_card(args.line, args.name, args.desc, args.meta, args.theme, Path(args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
