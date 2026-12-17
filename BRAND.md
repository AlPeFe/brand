# Brand Specification: alpefe / polaper

Especificación normativa completa de identidad visual, voz, tipografía, tokens y reglas por superficie para `alpefe` / `polaper`. Este archivo está pensado como referencia detallada para agentes de IA y desarrollo; para el resumen visual rápido, ver [README.md](README.md).

---

## 1. Identidad y voz

- **Firma**: `alpefe` / `polaper`. Son tags equivalentes de la misma persona, nunca una empresa separada ni un estudio ficticio.
- **Origen técnico**: `42.8°N` (dato de cabecera sin exposición personal innecesaria).
- **Alcance**: ingeniería práctica en `.NET`, Rust, Python, IA/agentes, infraestructura self-hosted, ciberseguridad, hardware pequeño y fotografía con cámara compacta.
- **Tono de voz**:
  - Directo, seco y veraz. Las mínimas palabras necesarias que sigan siendo ciertas.
  - Cero lenguaje de marketing, cero bio grandilocuente, cero métricas inventadas.
  - El trabajo privado se muestra con normalidad y se explica en una frase por lo que hace.

| Hacer (Sí) | Evitar (No) |
| :--- | :--- |
| Explicar qué hace el producto en una frase factual | Eslogans vacíos, adjetivos inflados o promesas comerciales |
| Superficies mate (`#d9dad3` claro, `#141513` oscuro) | Blancos puros (`#ffffff`) o negros puros (`#000000`) como fondo |
| Fuentes locales `.woff2` con `font-display: swap` | Google Fonts, CDNs externos o tipografías corporativas genéricas |
| Interfaz monocroma con acento rosa pálido (`#cf7ca6` / `#f2b8d8`) y LED verde | Gradientes neón, glassmorphism ruidoso o colores decorativos sin función |
| Teclas con bisel rígido (`2–3px`), navegación tipo softkey y pulsación `1px` | Navbars web genéricos rotos o sombras difusas gigantes |
| 0 a 3 badges sobrios en READMEs | Muros de shields de terceros o secciones de relleno |

---

## 2. Dirección visual

La identidad mezcla tres referencias que comparten la misma disciplina de hardware japonés:

1. **Calma Japandi / semi-industrial**: superficies mate, silencio visual, jerarquía clara y rejilla ortogonal.
2. **Hardware portátil japonés (NDS / 3DS)**: teclas físicas biseladas con sombra rígida inferior (`2–3px`), pantallas o pozos empotrados (`--well`), tarjetas táctiles con foco limpio y micro-animaciones precisas.
3. **Telefonía japonesa Keitai / Y2K (2000–2008)**: barra de estado superior unificada (marca **Matrix 3×3**, indicador de ruta, barras de señal, reloj local en vivo y switches físicos) + navegación integrada en un **softkey dock inferior** con atajos de teclado (`1`–`7`, `T`, `M`) y sonido táctil opcional (Web Audio API, apagado por defecto).

> **Regla de tono visual**: inspirarse en la ergonomía y limpieza del hardware portátil / keitai, nunca disfrazar el producto de videojuego ni usar jerga gamer. Que cada bloque se llame por lo que es (`NOTES`, `SETUP`, `PROJECTS`, `PHOTOS`).

### Marca y favicon

- **Símbolo oficial**: **Matrix 3×3** ([assets/logo-matrix-3x3.svg](assets/logo-matrix-3x3.svg)) — ficha cuadrada redondeada carbón (`#1b1c19`) con una matriz de 3×3 píxeles en hueso (`#f4f4ef`) y dos nodos encendidos en rosa pálido (`#f2b8d8`).
- Usar el mismo símbolo exacto como favicon (`svg` / `png` / `ico`) y lockup de cabecera para mantener coherencia en pestaña y página.

### Reglas estructurales de UI

- **Superficie base mate**: piedra cálida `Putty Stone` (`#d9dad3`) en modo claro y `Anodized Charcoal` (`#141513`) en modo oscuro.
- **Anti auto-oscurecimiento móvil**: incluir siempre `<meta name="color-scheme" content="light dark">` en `<head>` y sincronizar `document.documentElement.style.colorScheme` al cambiar de tema para evitar que navegadores móviles (Samsung Internet / Chrome Android) aplasten el contraste en OLED.
- **Tres planos claros**:
  - Fondo y banda de rejilla (`--bg`, `--band-bg`, `--grid-line`).
  - Pozos empotrados (`--well`, `--well-border`, `--well-outline`) para pantallas, previews y docks.
  - Superficies elevadas y tarjetas (`--surface`, `--tile-bg`, `--note-bg`, `--bezel`, `--key-shadow`).
- **Tacto físico y dinamismo contenido**:
  - Botones estándar: `border-bottom: 2px solid var(--key-shadow)` y `border-radius: 6px`.
  - Tarjetas clicables: `border-bottom: 3px solid var(--key-shadow)`, `border-radius: 13px`, elevación sutil en hover (`translateY(-2px)`) y hundimiento al pulsar (`translateY(1px)`).
  - Foco y selección: borde `--accent` rosa pálido y anillo `0 0 0 2px color-mix(in srgb, var(--accent) 26%, transparent)`.
  - Animaciones breves y con intención (boot de entrada una sola vez por sesión, entrada escalonada al filtrar, crossfade de frames, respiración sutil del LED), siempre desactivables con `prefers-reduced-motion: reduce`.
- **Color funcional**: toda la UI permanece monocroma salvo el acento rosa pálido (`--accent`), el estado operativo (`--led`), errores destructivos (`--danger`) y los micro-pills de tecnología o dominio.

---

## 3. Paleta de color y tokens

Fuente numérica oficial: [tokens/tokens.json](tokens/tokens.json). Variables CSS listas para copiar: [tokens/tokens.css](tokens/tokens.css).

### Superficies, tintas y estado

| Token CSS | Claro (`Putty Stone`) | Oscuro (`Anodized Charcoal`) | Uso |
| :--- | :--- | :--- | :--- |
| `--bg` | `#d9dad3` | `#141513` | Fondo principal de pantalla |
| `--band-bg` | `#d3d4cd` | `#10110f` | Banda de rejilla arquitectónica |
| `--surface` | `#f4f4ef` | `#232521` | Paneles, modales y controles elevados |
| `--note-bg` | `#f6f2e2` | `#26251d` | Panel cálido de notas y escritura |
| `--tile-bg` | `#f6f6f2` | `#252723` | Tarjetas interactivas |
| `--key-shadow` | `#b5b7ae` | `#080907` | Bisel físico inferior (`2–3px`) |
| `--ink` | `#1e1f1c` | `#f4f5f0` | Texto principal (alto contraste OLED) |
| `--ink-soft` | `#43453f` | `#d2d4cc` | Texto secundario y descripciones |
| `--muted` | `#676962` | `#a6a99f` | Metadatos, fechas y pies (>6.3:1 en oscuro) |
| `--accent` | `#cf7ca6` | `#f2b8d8` | Acento rosa pálido: foco, ruta activa y progreso |
| `--led` | `#2aa36b` | `#49d18e` | LED de estado activo, online u OK |
| `--danger` | `#f25f3a` | `#f25f3a` | Errores y acciones destructivas |

### Micro-pills de dominio y stack

Se renderizan en `OpenMono CondensedBold` (`75%`), mayúsculas compactas y contraste alto:

| Pill | Fondo | Tinta | Dominio / Stack | Ejemplos |
| :--- | :--- | :--- | :--- | :--- |
| `amber` | `#f4d35e` | `#1c190c` | Óptica, cámara, Kotlin, Python | `fuji-ptp-android`, `ozure` |
| `coral` | `#f58a6c` | `#1c0f0c` | Rust, CLI, utilidades de terminal | `hantho`, `kivotos`, `rafaga` |
| `lime` | `#a3e67a` | `#111f0a` | Hardware, embedded, ESP32, escritorio nativo | `mascota-esp32`, `pengdol` |
| `sky` | `#8cc8ff` | `#0b1929` | Proyectos privados, drivers, infraestructura | `x5h-printer`, `snapart` |
| `teal` | `#7ee0c6` | `#0a1f1a` | `.NET` / C#, datos, memoria persistente | `HanniGram`, `HanniMe` |
| `violet` | `#c6b5ff` | `#171029` | IA, PyTorch, LoRA, MCP | `sana-style-project`, `SqlServerMcp` |
| `ink` | `#262823` (claro) / `#e8e9e3` (oscuro) | `#f4f5f0` / `#141513` | Toolkits, shell, piezas transversales | `HanniPI`, `agent-skills` |

---

## 4. Tipografía (100% autoalojada + instalables de escritorio)

Ningún producto carga Google Fonts ni CDNs de terceros. Todas las fuentes viven en [assets/fonts/](assets/fonts/) en formato web `.woff2`, con sus versiones instalables `.ttf` en [assets/fonts/desktop/](assets/fonts/desktop/) y las licencias **SIL OFL 1.1** en [assets/fonts/licenses/](assets/fonts/licenses/) ([ArkPixel-OFL.txt](assets/fonts/licenses/ArkPixel-OFL.txt), [OpenMono-OFL.txt](assets/fonts/licenses/OpenMono-OFL.txt)).

| Rol | Familia | Web (`assets/fonts/`) | Escritorio (`assets/fonts/desktop/`) | Peso / Ancho | Uso |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Display / UI / Cartuchos** | `Ark Pixel 12px` *(v2026.11.10)* | `ark-pixel-12px-latin.woff2` (~12 KB) | `ark-pixel-12px-proportional-latin.ttf` | `400` / `100%` | Titulares (`h1`, `h2`), lockups, pestañas, botones y etiquetas de cartucho |
| **Cuerpo / Técnica / Código** | `OpenMono` *(v1.002)* | `OpenMono-Regular.woff2` | `OpenMono-Regular.ttf` | `400` / `100%` | Párrafos, descripciones, metadatos, pies y código |
| **Énfasis medio** | `OpenMono` *(v1.002)* | `OpenMono-Medium.woff2` | `OpenMono-Medium.ttf` | `500` / `100%` | Subtítulos técnicos y etiquetas activas |
| **Énfasis fuerte** | `OpenMono` *(v1.002)* | `OpenMono-Bold.woff2` | `OpenMono-Bold.ttf` | `700` / `100%` | Valores destacados y cabeceras de tabla |
| **Kickers / Micro-pills** | `OpenMono` *(v1.002)* | `OpenMono-CondensedBold.woff2` | `OpenMono-CondensedBold.ttf` | `700` / `75%` | Cabeceras de sección y micro-pills |
| **Índices / Slots / Frames** | `OpenMono` *(v1.002)* | `OpenMono-ExtraCondensedBold.woff2` | `OpenMono-ExtraCondensedBold.ttf` | `700` / `62.5%` | Numeración (`01`–`06`), `SLOT 01`, contadores y tickers |

### Reglas tipográficas

- **Ligaduras**: desactivar en texto de interfaz (`font-variant-ligatures: none;`) y mantener activas en bloques de código (`code, pre`).
- **Subset de `Ark Pixel 12px`**: el archivo completo de [TakWolf/ark-pixel-font](https://github.com/TakWolf/ark-pixel-font) (`assets/fonts/desktop/ark-pixel-12px-proportional-latin.ttf`) incluye CJK completo (~5.1 MB). En web usar siempre el subset de `assets/fonts/ark-pixel-12px-latin.woff2` (~12 KB, Latin + acentos + flechas + símbolos geométricos + Hiragana/Katakana).
- Si un proyecto web necesita ampliar rangos Unicode, regenerar el subset directamente desde el `.ttf` local del repo:

```bash
python3 -m fontTools.subset assets/fonts/desktop/ark-pixel-12px-proportional-latin.ttf \
  --unicodes="U+0020-007E,U+00A0-00FF,U+2013-2014,U+2022,U+2190-2199,U+25A0-25FF,U+3000-30FF" \
  --flavor=woff2 \
  --output-file=assets/fonts/ark-pixel-12px-latin.woff2
```

- **Raw GitHub**:
  - `https://raw.githubusercontent.com/AlPeFe/brand/main/assets/fonts/ark-pixel-12px-latin.woff2`
  - `https://raw.githubusercontent.com/AlPeFe/brand/main/assets/fonts/OpenMono-Regular.woff2`

---

## 5. Arquitectura de productos

Cada producto conserva su nombre propio, sin prefijos forzados ni marcas inventadas. Para mantener coherencia entre `alpefe.me`, GitHub y documentación, todo proyecto entra en una de estas **cuatro líneas**:

| Código | Línea | Pill habitual | Qué agrupa | Productos de referencia |
| :--- | :--- | :--- | :--- | :--- |
| `OPT` | **Optics & Imaging** | `amber` | Fotografía, control de cámara, imagen y modelos visuales | `fuji-ptp-android`, `ozure`, `rafaga`, `sana-style-project`, galería X100VI |
| `DEV` | **Hardware & IO** | `lime` | Dispositivos pequeños, drivers, periféricos y utilidades nativas | `mascota-esp32`, `x5h-printer`, `xiaomi-tv-debloat`, `pengdol` |
| `AGT` | **AI & Agents** | `violet` / `teal` | Agentes, memoria persistente, voz, MCP y skills | `HanniPI`, `HanniGram`, `SqlServerMcp`, `hermes-asterisk-voip`, `gam-mcp`, `agent-skills` |
| `ARC` | **Systems & Archives** | `coral` / `sky` | Utilidades self-hosted, archivo, gestión y web personal | `hantho`, `kivotos`, `kiku`, `snapart`, `alpefe-music-stack`, `tsnu-plataforma`, `alpefe.me` |

Al crear un producto nuevo:
1. Asignarle una línea (`OPT`, `DEV`, `AGT` o `ARC`).
2. Asignarle su color de micro-pill principal según dominio/stack.
3. Mantener su nombre limpio y corto, acompañado siempre de una frase factual de una línea.

---

## 6. Aplicación por superficie

### Repositorios y READMEs de GitHub

- **Cabecera**: título limpio (minúsculas o nombre exacto del proyecto) + una frase factual justo debajo explicando qué hace y para qué entorno.
- **Visual primero**: mostrar capturas, láminas o diagramas sobre fondo oscuro `#161715` o piedra `#d9dad3` con `OpenMono` en lugar de muros de texto.
- **Badges**: evitar muros de badges. Como máximo 2 o 3 etiquetas sobrias (lenguaje, licencia, estado) o ninguna.
- **Estructura mínima**: qué hace, captura/demo, cómo instalar/ejecutar y licencia.

### Webs, paneles y apps de escritorio

- Copiar [tokens/tokens.css](tokens/tokens.css) y las fuentes de [assets/fonts/](assets/fonts/) al directorio estático del proyecto (`assets/fonts/`, `public/fonts/` o `wwwroot/fonts/`).
- Soportar ambos temas (`Putty Stone` claro y `Anodized Charcoal` oscuro) respetando `prefers-color-scheme` y permitiendo override con `data-theme="light" | "dark"`.
- Respetar siempre `prefers-reduced-motion`, contraste legible y foco visible por teclado.
- Evitar frameworks pesados o dependencias externas cuando HTML/CSS/JS plano o binario nativo resuelvan mejor el problema.
- Estados vacíos y errores: una línea clara y una acción concreta, sin ilustraciones decorativas.

### Iconos y avatares de producto

- Vectoriales geométricos de un solo trazo (`stroke-width: 1.8–2`), sin degradados ni efectos 3D blandos.
- Montados sobre un cuadrado redondeado con uno de los colores de la paleta de micro-pills y tinta de alto contraste.

### CLIs y TUIs

- Salida directa, alineada en columnas cuando hay tablas y fácil de leer sin ruido visual.
- Uso mínimo de color semántico: verde para OK/activo, azul para foco/selección, ámbar para aviso y rojo coral para error.
- Sin banners ASCII gigantes en cada invocación.

---

## 7. Validación e integración con agentes

- **Validador determinista de colores**:

```bash
python3 scripts/check_brand.py --tokens tokens/tokens.json <archivos-ui...>
```

Devuelve exit code `1` si detecta colores hex fuera de `tokens/tokens.json` e imprime `archivo:línea`.

- **Regenerar las láminas del README** (si cambian tokens o productos):

```bash
python3 scripts/render_specimens.py
```

- **Integración con agentes (`AlPeFe/agent-skills`)**: la skill [`brand-guidelines`](https://github.com/AlPeFe/agent-skills/tree/main/skills/brand-guidelines) apunta directamente a este repositorio como fuente única de verdad.

---

## 8. Checklist antes de publicar

- [ ] Todos los colores salen de `tokens/tokens.json` o variables CSS (`check_brand.py` en verde).
- [ ] Tipografía `Ark Pixel 12px` (subset 12 KB) + `OpenMono` servida en local (`.woff2`, `font-display: swap`).
- [ ] Contraste legible y estados `hover` / `focus-visible` / `disabled` verificados en claro (`Putty Stone`) y oscuro (`Anodized Charcoal`).
- [ ] Producto ubicado en su línea (`OPT`, `DEV`, `AGT`, `ARC`) con copy directo y sin relleno comercial.
- [ ] Revisado en escritorio y móvil sin desbordes horizontales.
