#!/usr/bin/env python3
"""Valida que los colores hex usados en archivos UI pertenezcan a tokens.json y audita contrastes WCAG."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
URL_FRAGMENT_RE = re.compile(r"(?:https?://|href=|url\()[^\s\"')>]*")


def normalize_hex(value: str) -> str:
    h = value.upper()
    if len(h) == 4:
        return "#" + "".join(c * 2 for c in h[1:])
    return h


def collect_tokens(obj: object, out: set[str]) -> None:
    if isinstance(obj, dict):
        for v in obj.values():
            collect_tokens(v, out)
    elif isinstance(obj, list):
        for item in obj:
            collect_tokens(item, out)
    elif isinstance(obj, str) and HEX_RE.fullmatch(obj.strip()):
        out.add(normalize_hex(obj.strip()))


def rel_luminance(hex_color: str) -> float:
    h = normalize_hex(hex_color).lstrip("#")[:6]
    rgb = [int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(c1: str, c2: str) -> float:
    l1, l2 = rel_luminance(c1), rel_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def audit_tokens(data: dict) -> list[str]:
    issues: list[str] = []
    light = data["colors"]["light"]
    dark = data["colors"]["dark"]
    pills = data["colors"]["pills"]

    checks = [
        ("light.ink / light.bg", light["ink"], light["bg"], 7.0),
        ("light.ink / light.surface", light["ink"], light["surface"], 7.0),
        ("light.inkSoft / light.bg", light["inkSoft"], light["bg"], 4.5),
        ("light.muted / light.bg", light["muted"], light["bg"], 4.5),
        ("light.muted / light.surface", light["muted"], light["surface"], 4.5),
        ("light.accentOnFill / light.accentFill", light["accentOnFill"], light["accentFill"], 4.5),
        ("light.accentInk / light.bg", light["accentInk"], light["bg"], 4.5),
        ("light.accentInk / light.surface", light["accentInk"], light["surface"], 4.5),
        ("light.ledInk / light.surface", light["ledInk"], light["surface"], 4.5),
        ("light.danger / light.surface", light["danger"], light["surface"], 4.5),
        ("dark.ink / dark.bg", dark["ink"], dark["bg"], 7.0),
        ("dark.ink / dark.surface", dark["ink"], dark["surface"], 7.0),
        ("dark.inkSoft / dark.bg", dark["inkSoft"], dark["bg"], 7.0),
        ("dark.muted / dark.bg", dark["muted"], dark["bg"], 4.5),
        ("dark.muted / dark.surface", dark["muted"], dark["surface"], 4.5),
        ("dark.accentOnFill / dark.accentFill", dark["accentOnFill"], dark["accentFill"], 7.0),
        ("dark.accentInk / dark.bg", dark["accentInk"], dark["bg"], 7.0),
        ("dark.accentInk / dark.wellBg", dark["accentInk"], dark["wellBg"], 7.0),
        ("dark.ledInk / dark.bg", dark["ledInk"], dark["bg"], 4.5),
        ("dark.danger / dark.surface", dark["danger"], dark["surface"], 4.5),
    ]

    for label, fg, bg, minimum in checks:
        cr = contrast_ratio(fg, bg)
        if cr < minimum:
            issues.append(f"contrast {label}: {cr:.2f}:1 < {minimum:.1f}:1 ({fg} vs {bg})")

    for name, pill in pills.items():
        cr = contrast_ratio(pill["ink"], pill["bg"])
        if cr < 7.0:
            issues.append(f"contrast pill.{name}: {cr:.2f}:1 < 7.0:1 ({pill['ink']} vs {pill['bg']})")

    # Dark well must be darker than dark surface (recessed plane)
    if rel_luminance(dark["wellBg"]) >= rel_luminance(dark["surface"]):
        issues.append(f"plane depth: dark.wellBg ({dark['wellBg']}) must be darker than dark.surface ({dark['surface']})")

    return issues


def check_file(path: Path, allowed: set[str]) -> list[str]:
    issues: list[str] = []
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        return [f"{path}: no se pudo leer ({exc})"]

    for idx, raw in enumerate(lines, start=1):
        cleaned = URL_FRAGMENT_RE.sub("", raw)
        for match in HEX_RE.finditer(cleaned):
            raw_hex = match.group(0)
            norm = normalize_hex(raw_hex)
            if norm not in allowed:
                issues.append(
                    f"{path}:{idx}: color {raw_hex} fuera de tokens.json (usar token o variable CSS)"
                )
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Detecta colores hex fuera de tokens.json y audita contrastes WCAG.")
    parser.add_argument("--tokens", required=True, help="Ruta al archivo tokens.json")
    parser.add_argument("--audit-tokens", action="store_true", help="Verifica contrastes WCAG AA/AAA y planos en tokens.json")
    parser.add_argument("files", nargs="*", help="Archivos UI/CSS a validar")
    args = parser.parse_args()

    tokens_path = Path(args.tokens)
    try:
        data = json.loads(tokens_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Error leyendo {tokens_path}: {exc}", file=sys.stderr)
        return 2

    if not args.audit_tokens and not args.files:
        parser.error("Especifica archivos a validar o --audit-tokens")

    allowed: set[str] = set()
    collect_tokens(data, allowed)
    if not allowed:
        print(f"No se encontraron colores hex en {tokens_path}", file=sys.stderr)
        return 2

    all_issues: list[str] = []
    if args.audit_tokens:
        all_issues.extend(audit_tokens(data))

    for raw_file in args.files:
        p = Path(raw_file)
        if p.is_file():
            all_issues.extend(check_file(p, allowed))

    if all_issues:
        for issue in all_issues:
            print(issue)
        return 1
    if args.audit_tokens and not args.files:
        print("OK: todos los pares de contraste WCAG y planos en tokens.json pasan validación")
    return 0


if __name__ == "__main__":
    sys.exit(main())
