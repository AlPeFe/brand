![alpefe / polaper: Brand System v2](assets/specimens/hero.png)

<p align="center">
  <a href="BRAND.md"><strong>BRAND.md</strong> (guía normativa v2.0)</a> ·
  <a href="tokens/tokens.json"><code>tokens.json</code></a> ·
  <a href="tokens/tokens.css"><code>tokens.css</code></a> ·
  <a href="assets/matrix/"><code>matrix/</code> (SVGs 3×3)</a> ·
  <a href="assets/fonts/"><code>fonts/</code> (.woff2)</a> ·
  <a href="assets/fonts/desktop/"><code>desktop/</code> (.ttf)</a> ·
  <a href="scripts/build_tokens.py"><code>build_tokens.py</code></a> ·
  <a href="scripts/check_brand.py"><code>check_brand.py</code></a>
</p>

---

### Paleta calibrada (AA/AAA) y micro-pills minerales

![Paleta Putty Stone, Anodized Charcoal y micro-pills minerales](assets/specimens/palette.png)

### Tipografía autoalojada y rejilla de píxel entero

![Ark Pixel 12px en múltiplos de 12px y OpenMono autoalojadas](assets/specimens/typography.png)

### Controles fresados, sistema `Matrix 3×3` y líneas de producto

![Controles táctiles, patrones Matrix 3x3 y las 4 líneas de producto OPT, DEV, AGT y ARC](assets/specimens/components.png)

---

### Uso rápido

```bash
# 1. Web: copiar tokens generados y fuentes .woff2 al proyecto
cp tokens/tokens.css assets/fonts/*.woff2 <tu-proyecto>/assets/

# 2. Escritorio (Linux): instalar .ttf en el sistema
cp assets/fonts/desktop/*.ttf ~/.local/share/fonts/ && fc-cache -f

# 3. Regenerar CSS + SVGs desde tokens.json y validar contrastes + hex
python3 scripts/build_tokens.py
python3 scripts/check_brand.py --tokens tokens/tokens.json --audit-tokens <archivos-css-o-html...>

# 4. Regenerar las láminas visuales del README
python3 scripts/render_specimens.py
```

> **Para agentes e IA**: toda la especificación normativa (dirección Y2K portátil serio, reglas de contraste rosa AA/AAA, múltiplos enteros de 12px, sistema `Matrix 3×3`, fotografía X100VI, 1-bit térmico, CLI/TUI y checklist) vive en **[BRAND.md](BRAND.md)** y se integra con [AlPeFe/agent-skills](https://github.com/AlPeFe/agent-skills/tree/main/skills/brand-guidelines).
