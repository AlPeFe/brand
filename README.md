![alpefe / polaper: Brand System v2.1](assets/specimens/hero.png)

<p align="center">
  <a href="BRAND.md"><strong>BRAND.md</strong> (guía normativa v2.1)</a> ·
  <a href="tokens/tokens.json"><code>tokens.json</code></a> ·
  <a href="tokens/tokens.css"><code>tokens.css</code></a> ·
  <a href="assets/matrix/"><code>matrix/</code></a> ·
  <a href="assets/icons-16/"><code>icons-16/</code></a> ·
  <a href="assets/3d/"><code>3d/</code></a> ·
  <a href="assets/fonts/"><code>fonts/</code></a> ·
  <a href="scripts/render_repo_card.py"><code>render_repo_card.py</code></a>
</p>

---

### Paleta calibrada (AA/AAA) y micro-pills minerales

![Paleta Putty Stone, Anodized Charcoal y micro-pills minerales](assets/specimens/palette.png)

### Tipografía autoalojada y rejilla de píxel entero

![Ark Pixel 12px en múltiplos de 12px y OpenMono autoalojadas](assets/specimens/typography.png)

### Controles fresados, sistema `Matrix 3×3` y líneas de producto

![Controles táctiles, patrones Matrix 3x3 y las 4 líneas de producto OPT, DEV, AGT y ARC](assets/specimens/components.png)

### 3D ortográfico Bayer `4×4`, iconos `16×16` 1-bit y salida térmica Atkinson

![Renders 3D ortográficos tramados, iconos 16x16 1-bit y variantes térmicas Atkinson](assets/specimens/graphics.png)

---

### Uso rápido

```bash
# 1. Web: copiar tokens generados y fuentes .woff2 al proyecto
cp tokens/tokens.css assets/fonts/*.woff2 <tu-proyecto>/assets/

# 2. Escritorio (Linux): instalar .ttf en el sistema
cp assets/fonts/desktop/*.ttf ~/.local/share/fonts/ && fc-cache -f

# 3. Regenerar CSS, SVGs Matrix 3x3 y activos 3D/bitmap desde tokens.json
python3 scripts/build_tokens.py
python3 scripts/render_3d_assets.py

# 4. Validar contrastes WCAG + hex y regenerar láminas del README
python3 scripts/check_brand.py --tokens tokens/tokens.json --audit-tokens tokens/tokens.css
python3 scripts/render_specimens.py

# 5. Generar una tarjeta OG / cabecera de repositorio (1200x630)
python3 scripts/render_repo_card.py --line OPT --name fuji-ptp-android \
  --desc "Control USB/PTP y transferencia directa para Fujifilm X100VI." \
  --meta "KOTLIN · USB/PTP · X100VI" --theme dark --out card.png
```

> **Para agentes e IA**: toda la especificación normativa (dirección Y2K portátil serio, reglas de contraste rosa AA/AAA, múltiplos enteros de 12px, sistema `Matrix 3×3`, 3D ortográfico Bayer/Atkinson, iconos `16×16` 1-bit, fotografía X100VI, CLI/TUI y checklist) vive en **[BRAND.md](BRAND.md)** y se integra con [AlPeFe/agent-skills](https://github.com/AlPeFe/agent-skills/tree/main/skills/brand-guidelines).
