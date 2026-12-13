![alpefe / polaper: Brand System](assets/specimens/hero.png)

<p align="center">
  <a href="BRAND.md"><strong>BRAND.md</strong> (guía completa para IA)</a> ·
  <a href="tokens/tokens.json"><code>tokens.json</code></a> ·
  <a href="tokens/tokens.css"><code>tokens.css</code></a> ·
  <a href="assets/fonts/"><code>fonts/</code> (.woff2)</a> ·
  <a href="assets/fonts/desktop/"><code>desktop/</code> (.ttf)</a> ·
  <a href="assets/fonts/licenses/"><code>OFL</code></a> ·
  <a href="scripts/check_brand.py"><code>check_brand.py</code></a>
</p>

---

### Paleta y micro-pills

![Paleta Putty Stone, Anodized Charcoal y micro-pills](assets/specimens/palette.png)

### Tipografía autoalojada

![Ark Pixel 12px y OpenMono autoalojadas](assets/specimens/typography.png)

### Sistema táctil y líneas de producto

![Controles táctiles NDS/3DS y las 4 líneas de producto OPT, DEV, AGT y ARC](assets/specimens/components.png)

---

### Uso rápido

```bash
# 1. Web: copiar tokens y fuentes .woff2 al proyecto
cp tokens/tokens.css assets/fonts/*.woff2 <tu-proyecto>/assets/

# 2. Escritorio (Linux): instalar .ttf en el sistema
cp assets/fonts/desktop/*.ttf ~/.local/share/fonts/ && fc-cache -f

# 3. Validar colores hex contra tokens.json
python3 scripts/check_brand.py --tokens tokens/tokens.json <archivos-css-o-html...>
```

> **Para agentes e IA**: toda la especificación normativa (voz, reglas por superficie, iconos, CLI/TUI, subsetting y checklist) vive en **[BRAND.md](BRAND.md)** y se integra con [AlPeFe/agent-skills](https://github.com/AlPeFe/agent-skills/tree/main/skills/brand-guidelines). Las láminas de este README se regeneran con `python3 scripts/render_specimens.py`.
