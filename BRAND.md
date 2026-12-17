# Brand Specification: alpefe / polaper (v2.1)

Especificación normativa completa de identidad visual, voz, tipografía, tokens, sistema `Matrix 3×3` y reglas por superficie para `alpefe` / `polaper`. Este archivo es la referencia detallada para agentes de IA y desarrollo; para el resumen visual rápido, ver [README.md](README.md).

---

## 1. Identidad y voz

- **Firma**: `alpefe` / `polaper`. Son tags equivalentes de la misma persona, nunca una empresa separada ni un estudio ficticio.
- **Origen técnico**: `42.8°N` (dato de cabecera sin exposición personal innecesaria).
- **Alcance**: ingeniería práctica en `.NET`, Rust, Python, IA/agentes, infraestructura self-hosted, ciberseguridad, hardware pequeño (ESP32, impresión térmica 1-bit) y fotografía con cámara compacta (Fujifilm X100VI).
- **Tono de voz**:
  - Directo, seco y veraz. Las mínimas palabras necesarias que sigan siendo ciertas.
  - Cero lenguaje de marketing, cero bio grandilocuente, cero métricas inventadas.
  - El trabajo privado se muestra con normalidad y se explica en una frase por lo que hace.

| Hacer (Sí) | Evitar (No) |
| :--- | :--- |
| Explicar qué hace el producto en una frase factual | Eslogans vacíos, adjetivos inflados o promesas comerciales |
| Superficies mate (`#d9dad3` claro, `#141513` oscuro) | Blancos puros (`#ffffff`) o negros puros (`#000000`) como fondo |
| Fuentes locales `.woff2` con `font-display: swap` | Google Fonts, CDNs externos o tipografías corporativas genéricas |
| Interfaz monocroma con acento rosa calibrado AA/AAA y LED verde | Gradientes neón, glassmorphism ruidoso o colores decorativos sin función |
| Teclas mecanizadas con bisel rígido (`2–3px`) y radios concéntricos (`3–10px`) | Radios blando-juguete (`16–22px`), navbars genéricos o sombras difusas |
| Telemetría real en barra superior (ruta, reloj, estado online, tema, audio) | Barras de cobertura, batería o indicadores decorativos falsos |
| 0 a 3 badges sobrios en READMEs | Muros de shields de terceros o secciones de relleno |

---

## 2. Dirección visual: Hardware táctil japonés Y2K serio

La identidad une el rigor del **diseño industrial contemporáneo** con la ergonomía del **hardware portátil utilitario japonés (2001–2011)**:

1. **Instrumento industrial y calma Japandi** (*Teenage Engineering OP-XY*, *Monome*, *MUJI / Kenya Hara*): superficies mate, espacio vacío activo (*Ma*), jerarquía clara, rejilla ortogonal de `24px` y honestidad material.
2. **Keitai arquitectónico (2003–2008)** (*KDDI au Design Project*: **INFOBAR**, **neon**, **MEDIA SKIN**): bloques geométricos limpios, matriz LED que brilla sobre chasis mate (`Matrix 3×3`), barra superior sobria y navegación en **softkey dock inferior** con atajos de teclado (`1`–`4`, `T`, `M`).
3. **Portátil utilitario serio** (*Sony Clié*, *PSP XMB*, *Nintendo DSi / 3DS System Utility*): pozos empotrados (`--well`) que se hunden de verdad (pantalla OLED oscura `#0d0e0c` en modo oscuro), teclas biseladas con pulsación física `1px` y micro-sonido táctil opcional (Web Audio API, apagado por defecto).

> **Regla de tono visual**: inspirarse en la ergonomía de hardware portátil serio, nunca disfrazar el producto de videojuego ni usar jerga gamer. Cero atrezzo retro: cada indicador en pantalla debe representar un dato real. Cada sección se llama por lo que es (`NOTES`, `SETUP`, `PROJECTS`, `PHOTOS`).

### Marca `Matrix 3×3` y sistema por línea

- **Símbolo oficial**: **Matrix 3×3** ([assets/logo-matrix-3x3.svg](assets/logo-matrix-3x3.svg)) — chasis cuadrado fresado carbón (`#1b1c19`, `rx="6"`, borde `rgba(244,244,239,0.20)` para no fundirse en modo oscuro) con matriz 3×3 en hueso (`#f4f4ef`) y dos nodos encendidos en rosa pálido (`#f2b8d8`).
- **Variantes técnicas** ([assets/matrix/](assets/matrix/)):
  - Monocroma oscura (`logo-matrix-3x3-mono-dark.svg`) y clara (`logo-matrix-3x3-mono-light.svg`).
  - **1-bit puro** (`logo-matrix-3x3-1bit.svg`) sin opacidad intermedia para impresión térmica (`x5h-printer`), grabado o serigrafía.
- **Firmas generativas por línea de producto** (estilo *Monome* / *au neon*): cada línea activa un patrón fijo en la matriz 3×3 con su tinta mineral (`matrix-opt.svg`, `matrix-dev.svg`, `matrix-agt.svg`, `matrix-arc.svg`).
- **Área de respeto y mínimo**: dejar `1 módulo` libre alrededor del símbolo; tamaño mínimo `16px` en pantalla y `6mm` en impresión.

### Reglas estructurales de UI

- **Superficie base mate**: `Putty Stone` (`#d9dad3`) en modo claro y `Anodized Charcoal` (`#141513`) en modo oscuro.
- **Anti auto-oscurecimiento móvil**: incluir siempre `<meta name="color-scheme" content="light dark">` en `<head>` y sincronizar `document.documentElement.style.colorScheme` al cambiar de tema.
- **Tres planos reales (profundidad coherente en ambos temas)**:
  - **Plano hundido (`--well` / `--well-bg`)**: siempre más hondo que el chasis (`#e7e8e2` en claro, `#0d0e0c` OLED en oscuro) con sombra interior (`--well-shadow`) para pantallas, previews, inputs y lectores.
  - **Plano base y rejilla (`--bg`, `--band-bg`, `--grid-line`)**: rejilla arquitectónica de `24px` (armónica con `4px` y con `Ark Pixel 12px`).
  - **Plano elevado (`--surface`, `--tile-bg`, `--note-bg`, `--bezel`, `--key-shadow`)**: teclas, tarjetas y paneles con hilo superior especular (`inset 0 1px 0 var(--bezel-hi)`) y bisel inferior rígido (`2–3px`).
- **Radios fresados concéntricos** (`R_ext = R_int + padding`):
  - Micro-pills y tags: `3px` (`--radius-xs`).
  - Teclas, botones e inputs: `4px` (`--radius-sm`).
  - Pozos `--well` y tarjetas interactivas: `6px` (`--radius-md`).
  - Paneles internos y bloques: `8px` (`--radius-lg`).
  - Chasis, modales y softkey dock: `10px` (`--radius-frame` / `--radius-dock`).
- **Física mecánica y sonido táctil**:
  - Botones: `border-bottom: 2px solid var(--key-shadow)`. En hover elevan `-1px` (`120ms cubic-bezier(0.2, 0, 0, 1)`); al pulsar hunden `1px` y reducen el bisel (`60ms ease-out`, sin rebote elástico).
  - Foco y selección: borde `--accent-ink` y anillo `0 0 0 2px var(--accent-ring)`.
  - Sonido opcional (apagado por defecto, `-20dB`): máximo 3 *earcons* cortos y secos (clic de tecla `15ms`, cambio de modo `25ms`, límite/error `40ms`).
  - Respetar siempre `prefers-reduced-motion: reduce`.

---

## 3. Paleta de color y tokens (WCAG AA/AAA verificados)

Fuente única de verdad: [tokens/tokens.json](tokens/tokens.json). El archivo [tokens/tokens.css](tokens/tokens.css) **se genera automáticamente** con `python3 scripts/build_tokens.py`.

### Superficies, tintas y estados

| Token CSS | Claro (`Putty Stone`) | Oscuro (`Anodized Charcoal`) | Uso y regla de contraste |
| :--- | :--- | :--- | :--- |
| `--bg` | `#d9dad3` | `#141513` | Fondo principal de pantalla |
| `--band-bg` | `#d2d3cc` | `#10110f` | Banda de rejilla arquitectónica (`24px`) |
| `--surface` | `#f4f4ef` | `#1e201d` | Paneles, modales y controles elevados |
| `--note-bg` | `#f5f1e2` | `#23221b` | Panel cálido de notas y lectura |
| `--tile-bg` | `#f6f6f1` | `#222420` | Tarjetas interactivas |
| `--well-bg` | `#e7e8e2` | `#0d0e0c` | Pozo empotrado real (OLED hundido en oscuro) |
| `--key-shadow` | `#aeb0a7` | `#070806` | Bisel físico inferior (`2–3px`) |
| `--ink` | `#1e1f1c` | `#f4f5f0` | Texto principal (AAA: 11.7:1 claro / 16.7:1 oscuro) |
| `--ink-soft` | `#43453f` | `#cfd2c9` | Texto secundario y descripciones |
| `--muted` | `#595b55` | `#989c92` | Metadatos, fechas y pies (≥4.8:1 en claro, ≥6.5:1 en oscuro) |
| `--accent-fill` | `#e4b4cc` | `#f2b8d8` | Relleno rosa de acción primaria (siempre con `--accent-on-fill`) |
| `--accent-on-fill` | `#1e1f1c` | `#141513` | Tinta oscura sobre botón rosa (AAA: 9.2:1 claro / 11.0:1 oscuro) |
| `--accent-ink` | `#8c3964` | `#f2b8d8` | Enlaces, rutas activas y borde de foco (≥5.1:1 claro / 11.0:1 oscuro) |
| `--led` / `--led-ink` | `#2aa36b` / `#1e7a4f` | `#49d18e` / `#49d18e` | Punto LED (`--led`) y etiqueta textual de estado OK (`--led-ink`) |
| `--danger` | `#b83a1b` | `#f26846` | Errores y acciones destructivas (≥5.0:1 en ambos temas) |

> **Regla crítica del acento rosa**: nunca poner texto blanco sobre `#e4b4cc` ni `#f2b8d8`. En botones primarios usar siempre `--accent-fill` + `--accent-on-fill` (tinta oscura); para texto de acento, enlaces y anillos de foco usar siempre `--accent-ink`.

### Micro-pills minerales de dominio y stack (calibradas en OKLCH)

Se renderizan en `OpenMono CondensedBold` (`75%`), `border-radius: 3px`.
- **En catálogos, tablas y cards (uso por defecto)**: variante **mineral tintada** (fondo al `16–18%` de la tinta sobre `--surface` + borde `1px` + punto cuadrado de `6px` en color sólido) para mantener la calma monocroma y que el rosa de marca lidere.
- **En cabeceras de detalle o iconos**: variante **sólida** (contraste interno AAA ≥ 7.8:1).

| Pill | Fondo sólido | Tinta | Dominio / Stack | Ejemplos |
| :--- | :--- | :--- | :--- | :--- |
| `amber` | `#e6c86e` | `#1e1a0c` | Óptica, cámara, Kotlin, Python | `fuji-ptp-android`, `ozure` |
| `coral` | `#e5957e` | `#1f110d` | Rust, CLI, utilidades de terminal | `hantho`, `kivotos`, `rafaga` |
| `lime` | `#a8d889` | `#121e0c` | Hardware, embedded, ESP32, escritorio nativo | `mascota-esp32`, `x5h-printer`, `pengdol` |
| `sky` | `#9bc4e6` | `#0d1924` | Proyectos privados, drivers, infraestructura | `snapart` |
| `teal` | `#8cd4c0` | `#0c1e19` | `.NET` / C#, datos, memoria persistente | `HanniGram`, `HanniMe` |
| `violet` | `#bfb2ec` | `#161126` | IA, PyTorch, LoRA, MCP | `sana-style-project`, `SqlServerMcp` |
| `ink` | `#222420` (claro) / `#f4f5f0` (oscuro) | `#f4f5f0` / `#141513` | Toolkits, shell, piezas transversales | `HanniPI`, `agent-skills` |

---

## 4. Tipografía (100% autoalojada + disciplina del píxel)

Ningún producto carga Google Fonts ni CDNs de terceros. Fuentes web `.woff2` en [assets/fonts/](assets/fonts/), instalables `.ttf` en [assets/fonts/desktop/](assets/fonts/desktop/) y licencias **SIL OFL 1.1** en [assets/fonts/licenses/](assets/fonts/licenses/).

| Rol | Familia | Web (`assets/fonts/`) | Peso / Ancho | Tamaño / Escala | Uso |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Display / Lockups** | `Ark Pixel 12px` *(v2026.11.10)* | `ark-pixel-12px-latin.woff2` (~12 KB) | `400` / `100%` | **Múltiplos de 12px**: `12 / 24 / 36 / 48px` | `h1`, lockup de marca, títulos cortos (≤ 4 palabras) y etiquetas de cartucho |
| **Cuerpo / UI / Código** | `OpenMono` *(v1.002)* | `OpenMono-Regular.woff2` | `400` / `100%` | `12–13px` | Párrafos, botones descriptivos, descripciones, metadatos y código |
| **Énfasis medio** | `OpenMono` *(v1.002)* | `OpenMono-Medium.woff2` | `500` / `100%` | `12–13px` | Subtítulos técnicos y pestañas activas |
| **Énfasis fuerte** | `OpenMono` *(v1.002)* | `OpenMono-Bold.woff2` | `700` / `100%` | `13–14px` | Títulos de tarjeta, valores destacados y cabeceras de tabla |
| **Kickers / Micro-pills** | `OpenMono` *(v1.002)* | `OpenMono-CondensedBold.woff2` | `700` / `75%` | `10–11px` | Cabeceras de sección, rutas y micro-pills |
| **Índices / Telemetría** | `OpenMono` *(v1.002)* | `OpenMono-ExtraCondensedBold.woff2` | `700` / `62.5%` | `11–18px` | `01`–`06`, `SLOT 01`, `42.8°N`, EXIF, relojes y tickers |

### Reglas tipográficas obligatorias

- **Múltiplos enteros en `Ark Pixel 12px`**: usar siempre `12px`, `24px`, `36px` o `48px` con `font-weight: 400; font-synthesis: none;` para evitar el emborronado por faux-bold o escalado fraccional. Nunca usarla en párrafos, menús densos ni subtítulos largos.
- **Números tabulares**: activar `font-variant-numeric: tabular-nums;` en relojes, tablas, coordenadas, EXIF e índices.
- **Ligaduras**: desactivar en UI (`font-variant-ligatures: none;`) y mantener activas en código (`code, pre`).
- **Subset de `Ark Pixel 12px`**: regenerar desde el `.ttf` local si se amplían rangos Unicode:

```bash
python3 -m fontTools.subset assets/fonts/desktop/ark-pixel-12px-proportional-latin.ttf \
  --unicodes="U+0020-007E,U+00A0-00FF,U+2013-2014,U+2022,U+2190-2199,U+25A0-25FF,U+3000-30FF" \
  --flavor=woff2 \
  --output-file=assets/fonts/ark-pixel-12px-latin.woff2
```

---

## 5. Arquitectura de productos

Cada producto conserva su nombre propio, sin prefijos forzados. Todo proyecto entra en una de estas **cuatro líneas**, cada una con su patrón `Matrix 3×3` y su tinta mineral:

| Código | Línea | Pill | Matriz 3×3 | Qué agrupa | Productos de referencia |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `OPT` | **Optics & Imaging** | `amber` | [matrix-opt.svg](assets/matrix/matrix-opt.svg) | Fotografía, control de cámara, imagen y modelos visuales | `fuji-ptp-android`, `ozure`, `rafaga`, `sana-style-project`, galería X100VI |
| `DEV` | **Hardware & IO** | `lime` | [matrix-dev.svg](assets/matrix/matrix-dev.svg) | Dispositivos pequeños, impresión térmica, drivers y utilidades nativas | `mascota-esp32`, `x5h-printer`, `xiaomi-tv-debloat`, `pengdol` |
| `AGT` | **AI & Agents** | `violet` | [matrix-agt.svg](assets/matrix/matrix-agt.svg) | Agentes, memoria persistente, voz VoIP, MCP y skills | `HanniPI`, `HanniGram`, `SqlServerMcp`, `hermes-asterisk-voip`, `gam-mcp`, `agent-skills` |
| `ARC` | **Systems & Archives** | `coral` | [matrix-arc.svg](assets/matrix/matrix-arc.svg) | Utilidades self-hosted, CLIs en Rust, archivo y web personal | `hantho`, `kivotos`, `kiku`, `snapart`, `alpefe-music-stack`, `tsnu-plataforma`, `alpefe.me` |

---

## 6. Gráficos 3D y pixel art 1-bit (sistema dual por línea)

El 3D y los gráficos bitmap actúan como **documentación técnica e instrumento**, nunca como publicidad glossy ni pixel art arcade. Referentes principales: manuales axonométricos de **Teenage Engineering (`OP-XY`)**, vistas explosionadas CAD (**Nothing / FutureDeluxe**), **Lucas Pope (*Obra Dinn*)**, **Runevision (*Surface-Stable Fractal Dithering*)**, **Monome Norns (`128×64` OLED)** y **Panic Playdate**.

### Reglas de 3D ortográfico tramado ([assets/3d/](assets/3d/))

- **Proyección y luz**: cámara estrictamente **ortográfica** (sin fuga dramática; ángulo base `-36° / +28°`), material *clay* mate con una única luz direccional de laboratorio y aristas técnicas de `1px` estilo *Freestyle* (silueta + pliegues).
- **Dither bicromo + capa de acento separada**: el volumen 3D se trama únicamente en **2 tintas** (`Putty Stone` `#f4f4ef` ↔ `#1e1f1c` en claro; `#f4f5f0` ↔ `#0d0e0c` en oscuro). El rosa de acento (`#8c3964` / `#f2b8d8`) **nunca entra en el dither**: vive en una capa aparte (obturador, LED activo, nodo elevado, cota) para evitar grano sucio.
- **Algoritmo según soporte**:
  - **Web, OG cards y READMEs**: **Bayer ordenado `4×4`** (determinista, textura mecánica limpia, <4 KB por PNG a 3×). Mostrar siempre con `image-rendering: pixelated` en múltiplos enteros.
  - **Impresora térmica (`x5h-printer`) y OLED ESP32 (`128×64`)**: **Atkinson dithering** (descarta el 25% del error para compensar el *thermal bleed* del papel térmico y conservar blancos limpios).

### Reglas de pixel art utilitario `16×16` ([assets/icons-16/](assets/icons-16/))

- Rejilla exacta `16×16` con `shape-rendering="crispEdges"`, siluetas contundentes y espacio negativo limpio (sin *hue-shifting*, glows ni outlines cómic).
- Variantes generadas por línea: `light`, `dark` y `1bit`.
- **Regla de movimiento en trama**: si se anima un panel o sprite con dither `2×2`, desplazarlo en **incrementos pares (`2px`)** para evitar parpadeo.
- **Daemon de hardware**: para dispositivos ESP32/OLED evitar mascotas kawaii; usar la propia `Matrix 3×3` animada (pulso, barrido, alerta invertida) reflejando estado real del sistema.

| Línea | Icono `16×16` 1-bit | Objeto 3D ortográfico (`144²` Bayer `4×4`) |
| :--- | :--- | :--- |
| `OPT` | Visor / cámara telemétrica (`icon-opt-*.svg`) | Cámara compacta tipo X100VI con obturador rosa (`opt-*.png`) |
| `DEV` | Paquete IC con pines (`icon-dev-*.svg`) | Módulo ESP32 + pantalla OLED explosionada (`dev-*.png`) |
| `AGT` | Matriz 3×3 conectada (`icon-agt-*.svg`) | Núcleo físico isométrico `Matrix 3×3` (`agt-*.png`) |
| `ARC` | Rack 2U apilado (`icon-arc-*.svg`) | Torre modular self-hosted de 3 blades (`arc-*.png`) |

---

## 7. Aplicación por superficie

### Repositorios y READMEs de GitHub

- **Cabecera**: título limpio + una frase factual justo debajo explicando qué hace y para qué entorno.
- **Visual primero**: capturas, láminas o diagramas sobre `#141513` (`Anodized Charcoal`) o `#d9dad3` (`Putty Stone`) con `OpenMono` y trazo `1.5–2px` (estilo manual técnico).
- **Badges**: de 0 a 3 etiquetas sobrias (lenguaje, licencia, estado), nunca muros de shields.
- **Estructura mínima**: qué hace, captura/demo, cómo instalar/ejecutar y licencia.

### Webs, paneles y apps de escritorio

- Copiar [tokens/tokens.css](tokens/tokens.css) y [assets/fonts/](assets/fonts/) al directorio estático del proyecto.
- Soportar `Putty Stone` (claro) y `Anodized Charcoal` (oscuro) con `prefers-color-scheme` y override `data-theme="light" | "dark"`.
- Campos de texto y filtros en pozo hundido (`--well`), botones en plano elevado (`--tile-bg` + `--key-shadow`), estados completos (`default`, `hover`, `active`, `focus-visible`, `disabled`, `empty`, `error`).
- Evitar frameworks pesados cuando HTML/CSS/JS plano o binario nativo resuelvan mejor el problema.

### Fotografía (`OPT` / Fujifilm X100VI)

- Montaje tipo **hoja de contactos / visor óptico**: fondo mate neutro (`--bg` o `--well-bg`), margen generoso (*Ma*), cero texto ni degradados encima de la foto.
- Metadatos EXIF alineados bajo la imagen en `OpenMono ExtraCondensedBold` con `tabular-nums` (`23MM · F/2 · 1/500S · ISO 400`).

### Hardware pequeño e impresión térmica 1-bit (`DEV` / `x5h-printer`)

- Usar la variante **1-bit puro** (`assets/matrix/logo-matrix-3x3-1bit.svg`), `Ark Pixel 12px`, `OpenMono` y tramado **Atkinson / Bayer dithering** sin medios tonos grises embarrados.

### CLIs y TUIs

- Salida directa alineada en columnas (`tabular-nums`), sin banners ASCII gigantes en cada invocación.
- Equivalencia de color semántico (TrueColor / ANSI-16):
  - **OK / activo**: verde LED (`#49d18e` / `green`)
  - **Foco / selección**: rosa pálido (`#f2b8d8` / `magenta`)
  - **Aviso**: ámbar mineral (`#e6c86e` / `yellow`)
  - **Error**: coral-terracota (`#f26846` / `red`)
  - **Metadatos**: gris neutro (`#989c92` / `bright_black`)

---

## 8. Pipeline determinista y validación

`tokens/tokens.json` es la única fuente de verdad; CSS, SVGs, activos 3D/bitmap, tarjetas OG y specimens se derivan de él:

```bash
# 1. Regenerar tokens/tokens.css y SVGs Matrix 3x3 desde tokens/tokens.json
python3 scripts/build_tokens.py

# 2. Regenerar iconos 16x16 1-bit y renders 3D ortográficos (Bayer 4x4 + Atkinson)
python3 scripts/render_3d_assets.py

# 3. Verificar sincronización y auditar contrastes WCAG AA/AAA + hex en archivos UI
python3 scripts/build_tokens.py --check
python3 scripts/check_brand.py --tokens tokens/tokens.json --audit-tokens <archivos-ui...>

# 4. Regenerar las láminas del README
python3 scripts/render_specimens.py

# 5. Generar una tarjeta OG / cabecera de repositorio (1200x630 a 2x HiDPI)
python3 scripts/render_repo_card.py --line OPT --name fuji-ptp-android \
  --desc "Control USB/PTP y transferencia directa para Fujifilm X100VI." \
  --meta "KOTLIN · USB/PTP · X100VI" --theme dark --out card.png
```

- **Integración con agentes (`AlPeFe/agent-skills`)**: la skill [`brand-guidelines`](https://github.com/AlPeFe/agent-skills/tree/main/skills/brand-guidelines) apunta directamente a este repositorio.

---

## 9. Checklist antes de publicar

- [ ] Todos los colores salen de `tokens/tokens.json` o variables CSS (`check_brand.py --audit-tokens` en verde).
- [ ] `tokens/tokens.css` y `assets/matrix/*.svg` sincronizados (`build_tokens.py --check` en verde).
- [ ] `Ark Pixel 12px` usada solo en múltiplos de `12px` (`12 / 24 / 36 / 48px`) con `font-synthesis: none` + `OpenMono` local `.woff2`.
- [ ] Acento rosa con contraste AA/AAA (`--accent-fill` + `--accent-on-fill` en botones, `--accent-ink` en texto/bordes).
- [ ] Pozo `--well` realmente hundido en oscuro (`#0d0e0c`) y cero métricas decorativas falsas en barras de estado.
- [ ] Producto ubicado en su línea (`OPT`, `DEV`, `AGT`, `ARC`) con copy directo y revisado en escritorio y móvil.
