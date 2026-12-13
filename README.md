# brand

Sistema de identidad visual, voz, tipografía, tokens y arquitectura de producto para `alpefe` / `polaper`.

Este repositorio es la fuente única de verdad del branding de todos los productos de `alpefe` / `polaper` (webs, apps de escritorio, CLIs, repositorios de GitHub y documentación). Aquí viven la guía normativa ([BRAND.md](BRAND.md)), los tokens listos para consumir ([tokens/tokens.json](tokens/tokens.json) y [tokens/tokens.css](tokens/tokens.css)), las fuentes autoalojadas ([assets/fonts/](assets/fonts/)) y el validador determinista ([scripts/check_brand.py](scripts/check_brand.py)).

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
| Superficies mate (`#d9dad3` claro, `#161715` oscuro) | Blancos puros (`#ffffff`) o negros puros (`#000000`) como fondo |
| Fuentes locales `.woff2` con `font-display: swap` | Google Fonts, CDNs externos o tipografías corporativas genéricas |
| Interfaz monocroma con acento azul 3DS y LED verde | Gradientes neón, glassmorphism ruidoso o colores decorativos sin función |
| Teclas con bisel rígido (`2–3px`) y pulsación `1px` | Sombras difusas gigantes o animaciones lentas sin sentido físico |
| 0 a 3 badges sobrios en READMEs | Muros de shields de terceros o secciones de relleno |

---

## 2. Dirección visual

La identidad mezcla dos referencias concretas:

1. **Calma Japandi / semi-industrial**: superficies mate, silencio visual, jerarquía clara y rejilla ortogonal.
2. **Interfaz táctil Nintendo DS / DSi / 3DS**: teclas físicas biseladas con sombra rígida inferior (`2–3px`), pantallas o pozos empotrados (`--well`), bisagra sutil `L / R`, anillo azul de foco (`#2b7de9` / `#5aa2ff`) y LED verde de estado (`#2aa36b` / `#49d18e`).

### Reglas estructurales de UI

- **Superficie base mate**: piedra cálida `Putty Stone` (`#d9dad3`) en modo claro y `Anodized Charcoal` (`#161715`) en modo oscuro.
- **Tres planos claros**:
  - Fondo y banda de rejilla (`--bg`, `--band-bg`, `--grid-line`).
  - Pozos empotrados (`--well`, `--well-border`, `--well-outline`) para pantallas, previews y docks.
  - Superficies elevadas y cartuchos (`--surface`, `--tile-bg`, `--bezel`, `--key-shadow`).
- **Tacto físico**:
  - Botones estándar: `border-bottom: 2px solid var(--key-shadow)` y `border-radius: 6px`.
  - Cartuchos / tarjetas clicables: `border-bottom: 3px solid var(--key-shadow)`, `border-radius: 13px`, elevación sutil en hover (`translateY(-2px)`) y hundimiento al pulsar (`translateY(1px)`).
  - Foco por teclado: borde `--accent` y anillo `0 0 0 2px color-mix(in srgb, var(--accent) 28%, transparent)`.
- **Color funcional**: toda la UI permanece monocroma salvo el foco/acción primaria (`--accent`), el estado operativo (`--led`), errores destructivos (`--danger`) y los micro-pills de tecnología o dominio.

---

## 3. Paleta de color y tokens

La fuente numérica oficial está en [tokens/tokens.json](tokens/tokens.json) y las variables listas para importar en [tokens/tokens.css](tokens/tokens.css).

### Superficies, tintas y estado

| Token CSS | Claro (`Putty Stone`) | Oscuro (`Anodized Charcoal`) | Uso |
| :--- | :--- | :--- | :--- |
| `--bg` | `#d9dad3` | `#161715` | Fondo principal de pantalla |
| `--band-bg` | `#d3d4cd` | `#111210` | Banda de rejilla arquitectónica |
| `--surface` | `#f4f4ef` | `#20221e` | Paneles, modales y controles elevados |
| `--tile-bg` | `#f6f6f2` | `#1d1f1c` | Cartuchos y tarjetas interactivas |
| `--key-shadow` | `#b5b7ae` | `#0a0b09` | Bisel físico inferior (`2–3px`) |
| `--ink` | `#1e1f1c` | `#e8e9e3` | Texto principal |
| `--ink-soft` | `#43453f` | `#b6b8b0` | Texto secundario y descripciones |
| `--muted` | `#676962` | `#82857c` | Metadatos, fechas y pies de foto |
| `--accent` | `#2b7de9` | `#5aa2ff` | Anillo de foco 3DS y acción primaria (máx. 1 por vista) |
| `--led` | `#2aa36b` | `#49d18e` | LED de estado activo, online u OK |
| `--danger` | `#f25f3a` | `#f25f3a` | Errores y acciones destructivas |

### Micro-pills de dominio y stack

Los micro-pills aportan la única nota cromática repetida del sistema. Se renderizan en `OpenMono CondensedBold` (`75%`), mayúsculas compactas y contraste alto:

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

## 4. Tipografía (100% autoalojada)

Ningún producto carga Google Fonts ni CDNs de terceros. Todas las fuentes viven en [assets/fonts/](assets/fonts/) en formato `.woff2` (licencia **SIL OFL 1.1**) y se declaran con `font-display: swap`:

| Rol | Familia | Archivo en `assets/fonts/` | Peso / Ancho | Uso |
| :--- | :--- | :--- | :--- | :--- |
| **Display / UI / Cartuchos** | `Ark Pixel 12px` *(subset ~12 KB)* | `ark-pixel-12px-latin.woff2` | `400` / `100%` | Titulares (`h1`, `h2`), lockups, pestañas, botones y etiquetas de cartucho |
| **Cuerpo / Técnica / Código** | `OpenMono` | `OpenMono-Regular.woff2` | `400` / `100%` | Párrafos, descripciones, metadatos, pies y código |
| **Énfasis medio** | `OpenMono` | `OpenMono-Medium.woff2` | `500` / `100%` | Subtítulos técnicos y etiquetas activas |
| **Énfasis fuerte** | `OpenMono` | `OpenMono-Bold.woff2` | `700` / `100%` | Valores destacados y cabeceras de tabla |
| **Kickers / Micro-pills** | `OpenMono` | `OpenMono-CondensedBold.woff2` | `700` / `75%` | Cabeceras de sección y micro-pills |
| **Índices / Slots / Frames** | `OpenMono` | `OpenMono-ExtraCondensedBold.woff2` | `700` / `62.5%` | Numeración (`01`–`06`), `SLOT 01`, contadores y tickers |

### Reglas tipográficas

- **Ligaduras**: desactivar en texto de interfaz (`font-variant-ligatures: none;`) y mantener activas en bloques de código (`code, pre`).
- **Subset de `Ark Pixel 12px`**: el archivo original de [TakWolf/ark-pixel-font](https://github.com/TakWolf/ark-pixel-font) pesa ~790 KB por incluir CJK completo. El subset de `assets/fonts/ark-pixel-12px-latin.woff2` incluye Latin, acentos, flechas, símbolos geométricos y Hiragana/Katakana en **~12 KB**.
- Si un proyecto necesita ampliar rangos Unicode, regenerar el subset así:

```bash
python3 -m fontTools.subset ark-pixel-12px-proportional-latin.ttf.woff2 \
  --unicodes="U+0020-007E,U+00A0-00FF,U+2013-2014,U+2022,U+2190-2199,U+25A0-25FF,U+3000-30FF" \
  --flavor=woff2 \
  --output-file=ark-pixel-12px-latin.woff2
```

- **Descarga directa (raw GitHub)**:
  - `https://raw.githubusercontent.com/AlPeFe/brand/main/assets/fonts/ark-pixel-12px-latin.woff2`
  - `https://raw.githubusercontent.com/AlPeFe/brand/main/assets/fonts/OpenMono-Regular.woff2`

---

## 5. Arquitectura de productos

Cada producto conserva su nombre propio, sin prefijos forzados ni marcas inventadas. Para dar coherencia entre `alpefe.me`, GitHub y la documentación, todo proyecto entra en una de estas **cuatro líneas**:

| Código | Línea | Pill habitual | Qué agrupa | Productos de referencia |
| :--- | :--- | :--- | :--- | :--- |
| `OPT` | **Optics & Imaging** | `amber` | Fotografía, control de cámara, imagen y modelos visuales | `fuji-ptp-android`, `ozure`, `rafaga`, `sana-style-project`, galería X100VI |
| `DEV` | **Hardware & IO** | `lime` | Dispositivos pequeños, drivers, periféricos y utilidades nativas | `mascota-esp32`, `x5h-printer`, `xiaomi-tv-debloat`, `pengdol` |
| `AGT` | **AI & Agents** | `violet` / `teal` | Agentes, memoria persistente, voz, MCP y skills | `HanniPI`, `HanniGram`, `SqlServerMcp`, `hermes-asterisk-voip`, `gam-mcp`, `agent-skills` |
| `ARC` | **Systems & Archives** | `coral` / `sky` | Utilidades self-hosted, archivo, gestión y web personal | `hantho`, `kivotos`, `kiku`, `snapart`, `alpefe-music-stack`, `tsnu-plataforma`, `alpefe.me` |

Cuando se crea un producto nuevo:
1. Asignarle una línea (`OPT`, `DEV`, `AGT` o `ARC`).
2. Asignarle su color de micro-pill principal según dominio/stack.
3. Mantener su nombre limpio y corto, acompañado siempre de una frase factual de una línea.

---

## 6. Aplicación por superficie

### Repositorios y READMEs de GitHub

- **Cabecera**: título limpio (minúsculas o nombre exacto del proyecto) + una frase factual justo debajo explicando qué hace y para qué entorno.
- **Badges**: evitar muros de badges. Como máximo 2 o 3 etiquetas sobrias (lenguaje, licencia, estado) o ninguna.
- **Capturas y diagramas**: renderizar sobre fondo oscuro `#161715` o piedra `#d9dad3` con tipografía `OpenMono`.
- **Estructura mínima**: qué hace, requisitos reales, cómo instalar/ejecutar y licencia. Sin texto de relleno.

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

## 7. Cómo usarlo en un producto nuevo (y con agentes)

### Uso manual en cualquier proyecto

1. Copia `tokens/tokens.css` y las fuentes que necesites desde `assets/fonts/`.
2. Ajusta la ruta de los `@font-face` a tu carpeta estática (`/fonts/...` o `assets/fonts/...`).
3. Usa las variables CSS (`var(--bg)`, `var(--surface)`, `var(--ink)`, `var(--accent)`, `var(--key-shadow)`, etc.) sin hardcodear hex nuevos.
4. Valida tus archivos de estilo o vistas antes de cerrar el cambio:

```bash
python3 scripts/check_brand.py --tokens tokens/tokens.json src/styles.css
```

El validador devuelve exit code `1` si encuentra cualquier color hex que no pertenezca a `tokens/tokens.json` e imprime `archivo:línea`.

### Integración con agentes de código (`AlPeFe/agent-skills`)

La skill [`brand-guidelines`](https://github.com/AlPeFe/agent-skills/tree/main/skills/brand-guidelines) de [AlPeFe/agent-skills](https://github.com/AlPeFe/agent-skills) usa este repositorio como referencia canónica para el branding de `alpefe` / `polaper` (sin duplicar fuentes ni desincronizar la paleta). Al trabajar en UI o copy con un agente, basta con pedirle aplicar `brand-guidelines` apuntando a `AlPeFe/brand`.

---

## 8. Estructura del repositorio

```text
brand/
├── README.md                              # Manual completo del sistema de marca
├── BRAND.md                               # Referencia compacta normativa
├── tokens/
│   ├── tokens.json                        # Fuente de verdad numérica (colores, tipografía, radios, líneas)
│   └── tokens.css                         # Variables CSS + @font-face listas para copiar
├── assets/
│   └── fonts/
│       ├── ark-pixel-12px-latin.woff2     # Display / UI (~12 KB, SIL OFL 1.1)
│       ├── OpenMono-Regular.woff2         # 400 / 100% (SIL OFL 1.1)
│       ├── OpenMono-Medium.woff2          # 500 / 100%
│       ├── OpenMono-Bold.woff2            # 700 / 100%
│       ├── OpenMono-CondensedBold.woff2   # 700 / 75%
│       └── OpenMono-ExtraCondensedBold.woff2 # 700 / 62.5%
└── scripts/
    └── check_brand.py                     # Validador determinista de colores hex contra tokens.json
```

---

## 9. Checklist antes de publicar

- [ ] Todos los colores salen de `tokens/tokens.json` o variables CSS (`check_brand.py` en verde).
- [ ] Tipografía `Ark Pixel 12px` (subset 12 KB) + `OpenMono` servida en local (`.woff2`, `font-display: swap`).
- [ ] Contraste legible y estados `hover` / `focus-visible` / `disabled` verificados en claro (`Putty Stone`) y oscuro (`Anodized Charcoal`).
- [ ] Producto ubicado en su línea (`OPT`, `DEV`, `AGT`, `ARC`) con copy directo y sin relleno comercial.
- [ ] Revisado en escritorio y móvil sin desbordes horizontales.
