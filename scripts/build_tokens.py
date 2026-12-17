#!/usr/bin/env python3
"""Generate tokens/tokens.css and Matrix 3x3 SVG assets from tokens/tokens.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOKENS_JSON = ROOT / "tokens" / "tokens.json"
TOKENS_CSS = ROOT / "tokens" / "tokens.css"
LOGO_MAIN = ROOT / "assets" / "logo-matrix-3x3.svg"
MATRIX_DIR = ROOT / "assets" / "matrix"


def build_css(data: dict) -> str:
    light = data["colors"]["light"]
    dark = data["colors"]["dark"]
    pills = data["colors"]["pills"]
    typo = data["typography"]
    scale = typo["scale"]
    radius = data["radius"]
    grid = data["grid"]
    motion = data["motion"]

    def theme_block(theme: dict, indent: str = "  ") -> str:
        lines = [
            f"{indent}--bg: {theme['bg'].lower()};",
            f"{indent}--band-bg: {theme['bandBg'].lower()};",
            f"{indent}--surface: {theme['surface'].lower()};",
            f"{indent}--note-bg: {theme['noteBg'].lower()};",
            f"{indent}--tile-bg: {theme['tileBg'].lower()};",
            f"{indent}--well-bg: {theme['wellBg'].lower()};",
            f"{indent}--key-shadow: {theme['keyShadow'].lower()};",
            f"{indent}--ink: {theme['ink'].lower()};",
            f"{indent}--ink-soft: {theme['inkSoft'].lower()};",
            f"{indent}--muted: {theme['muted'].lower()};",
            f"{indent}--accent: {theme['accent'].lower()};",
            f"{indent}--accent-fill: {theme['accentFill'].lower()};",
            f"{indent}--accent-on-fill: {theme['accentOnFill'].lower()};",
            f"{indent}--accent-ink: {theme['accentInk'].lower()};",
            f"{indent}--accent-ring: {theme['accentRing']};",
            f"{indent}--led: {theme['led'].lower()};",
            f"{indent}--led-ink: {theme['ledInk'].lower()};",
            f"{indent}--danger: {theme['danger'].lower()};",
            "",
            f"{indent}--grid-line: {theme['gridLine']};",
            f"{indent}--well: {theme['well'].lower()};",
            f"{indent}--well-border: {theme['wellBorder']};",
            f"{indent}--well-outline: {theme['wellOutline']};",
            f"{indent}--well-shadow: {theme['wellShadow']};",
            f"{indent}--bezel: {theme['bezel']};",
            f"{indent}--bezel-hi: {theme['bezelHi']};",
            f"{indent}--tile-border: {theme['tileBorder']};",
            f"{indent}--rule: {theme['rule']};",
            f"{indent}--rule-strong: {theme['ruleStrong']};",
            f"{indent}--hover: {theme['hover']};",
        ]
        return "\n".join(lines)

    return f"""/* ==========================================================================
   alpefe / polaper — Brand Tokens & Self-Hosted Typography (v{data['version']})
   Generated from tokens/tokens.json via scripts/build_tokens.py — do not edit by hand.
   Source of truth: {data['repo']}
   ========================================================================== */

@font-face {{
  font-family: "ArkPixel";
  src: url("../assets/fonts/ark-pixel-12px-latin.woff2") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}}

@font-face {{
  font-family: "OpenMono";
  src: url("../assets/fonts/OpenMono-Regular.woff2") format("woff2");
  font-weight: 400;
  font-stretch: 100%;
  font-style: normal;
  font-display: swap;
}}

@font-face {{
  font-family: "OpenMono";
  src: url("../assets/fonts/OpenMono-Medium.woff2") format("woff2");
  font-weight: 500;
  font-stretch: 100%;
  font-style: normal;
  font-display: swap;
}}

@font-face {{
  font-family: "OpenMono";
  src: url("../assets/fonts/OpenMono-Bold.woff2") format("woff2");
  font-weight: 700;
  font-stretch: 100%;
  font-style: normal;
  font-display: swap;
}}

@font-face {{
  font-family: "OpenMono";
  src: url("../assets/fonts/OpenMono-CondensedBold.woff2") format("woff2");
  font-weight: 700;
  font-stretch: 75%;
  font-style: normal;
  font-display: swap;
}}

@font-face {{
  font-family: "OpenMono";
  src: url("../assets/fonts/OpenMono-ExtraCondensedBold.woff2") format("woff2");
  font-weight: 700;
  font-stretch: 62.5%;
  font-style: normal;
  font-display: swap;
}}

:root {{
  /* Light mode — {light['name']} */
{theme_block(light, "  ")}

  /* Mineral domain / stack micro-pills */
  --pill-amber-bg: {pills['amber']['bg'].lower()};   --pill-amber-ink: {pills['amber']['ink'].lower()};
  --pill-coral-bg: {pills['coral']['bg'].lower()};   --pill-coral-ink: {pills['coral']['ink'].lower()};
  --pill-lime-bg: {pills['lime']['bg'].lower()};    --pill-lime-ink: {pills['lime']['ink'].lower()};
  --pill-sky-bg: {pills['sky']['bg'].lower()};     --pill-sky-ink: {pills['sky']['ink'].lower()};
  --pill-teal-bg: {pills['teal']['bg'].lower()};    --pill-teal-ink: {pills['teal']['ink'].lower()};
  --pill-violet-bg: {pills['violet']['bg'].lower()};  --pill-violet-ink: {pills['violet']['ink'].lower()};
  --pill-ink-bg: {pills['inkLight']['bg'].lower()};     --pill-ink-ink: {pills['inkLight']['ink'].lower()};

  /* Typography & integer pixel scale */
  --font-display: {typo['display']};
  --font-mono: {typo['mono']};
  --font-sans: {typo['fallbackSans']};
  --text-display-sm: {scale['displaySm']};
  --text-display-md: {scale['displayMd']};
  --text-display-lg: {scale['displayLg']};
  --text-display-xl: {scale['displayXl']};
  --text-body: {scale['body']};
  --text-body-sm: {scale['bodySm']};
  --text-caption: {scale['caption']};
  --text-kicker: {scale['kicker']};
  --text-index: {scale['index']};

  /* Architectural grid & concentric machined radii */
  --space-unit: {grid['baseUnit']};
  --grid-cell: {grid['cell']};
  --radius-xs: {radius['xs']};
  --radius-sm: {radius['sm']};
  --radius-md: {radius['md']};
  --radius-lg: {radius['lg']};
  --radius-frame: {radius['frame']};
  --radius-dock: {radius['dock']};
  --radius-full: {radius['full']};

  /* Mechanical detent motion */
  --dur-press: {motion['pressMs']}ms;
  --dur-focus: {motion['focusMs']}ms;
  --dur-panel: {motion['panelMs']}ms;
  --ease-detent: {motion['easing']};
}}

@media (prefers-color-scheme: dark) {{
  :root:not([data-theme="light"]) {{
    /* Dark mode — {dark['name']} */
{theme_block(dark, "    ")}

    --pill-ink-bg: {pills['inkDark']['bg'].lower()};
    --pill-ink-ink: {pills['inkDark']['ink'].lower()};
  }}
}}

:root[data-theme="dark"] {{
  /* Dark mode — {dark['name']} */
{theme_block(dark, "  ")}

  --pill-ink-bg: {pills['inkDark']['bg'].lower()};
  --pill-ink-ink: {pills['inkDark']['ink'].lower()};
}}
"""


def render_matrix_svg(
    pattern: list[int],
    *,
    housing: str | None,
    border: str | None,
    on_color: str,
    accent_color: str,
    dim_opacity: float = 0.28,
) -> str:
    coords = [7.0, 13.75, 20.5]
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">']
    if housing is not None:
        stroke_attr = f' stroke="{border}" stroke-width="1"' if border else ""
        lines.append(f'  <rect x="0.5" y="0.5" width="31" height="31" rx="6" fill="{housing}"{stroke_attr}/>')
    for idx, val in enumerate(pattern):
        row, col = divmod(idx, 3)
        x = coords[col]
        y = coords[row]
        if val == 0:
            if dim_opacity > 0:
                lines.append(f'  <rect x="{x:g}" y="{y:g}" width="4.5" height="4.5" rx="1" fill="{on_color}" opacity="{dim_opacity}"/>')
        elif val == 1:
            lines.append(f'  <rect x="{x:g}" y="{y:g}" width="4.5" height="4.5" rx="1" fill="{on_color}"/>')
        else:
            lines.append(f'  <rect x="{x:g}" y="{y:g}" width="4.5" height="4.5" rx="1" fill="{accent_color}"/>')
    lines.append("</svg>\n")
    return "\n".join(lines)


def build_svgs(data: dict) -> dict[Path, str]:
    mark = data["colors"]["mark"]
    housing = mark["housing"].lower()
    pixel_on = mark["pixelOn"].lower()
    pixel_accent = mark["pixelAccent"].lower()
    brand_pat = data["matrix3x3"]["brand"]
    pills = data["colors"]["pills"]
    line_to_pill = {item["code"]: item["pill"] for item in data["productLines"]}

    files: dict[Path, str] = {
        LOGO_MAIN: render_matrix_svg(
            brand_pat,
            housing=housing,
            border="rgba(244,244,239,0.20)",
            on_color=pixel_on,
            accent_color=pixel_accent,
        ),
        MATRIX_DIR / "logo-matrix-3x3-mono-dark.svg": render_matrix_svg(
            brand_pat,
            housing=None,
            border=None,
            on_color=data["colors"]["light"]["ink"].lower(),
            accent_color=data["colors"]["light"]["ink"].lower(),
            dim_opacity=0.22,
        ),
        MATRIX_DIR / "logo-matrix-3x3-mono-light.svg": render_matrix_svg(
            brand_pat,
            housing=None,
            border=None,
            on_color=data["colors"]["dark"]["ink"].lower(),
            accent_color=data["colors"]["dark"]["ink"].lower(),
            dim_opacity=0.22,
        ),
        MATRIX_DIR / "logo-matrix-3x3-1bit.svg": render_matrix_svg(
            brand_pat,
            housing=None,
            border=None,
            on_color=data["colors"]["light"]["ink"].lower(),
            accent_color=data["colors"]["light"]["ink"].lower(),
            dim_opacity=0.0,
        ),
    }

    for code, pat in data["matrix3x3"]["lines"].items():
        pill_bg = pills[line_to_pill[code]]["bg"].lower()
        files[MATRIX_DIR / f"matrix-{code.lower()}.svg"] = render_matrix_svg(
            pat,
            housing=housing,
            border="rgba(244,244,239,0.20)",
            on_color=pixel_on,
            accent_color=pill_bg,
        )
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Build tokens.css and Matrix 3x3 SVGs from tokens.json.")
    parser.add_argument("--check", action="store_true", help="Exit 1 if generated files are out of sync.")
    args = parser.parse_args()

    data = json.loads(TOKENS_JSON.read_text(encoding="utf-8"))
    targets = {TOKENS_CSS: build_css(data), **build_svgs(data)}

    if args.check:
        stale = []
        for path, expected in targets.items():
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(str(path.relative_to(ROOT)))
        if stale:
            print("Out-of-sync generated artifacts:", ", ".join(stale), file=sys.stderr)
            return 1
        print("OK: tokens.css and Matrix 3x3 SVGs match tokens.json")
        return 0

    for path, content in targets.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
