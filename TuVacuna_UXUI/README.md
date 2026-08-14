# TuVacuna

Plataforma web para digitalizar y administrar la historia de vacunación propia y del grupo familiar.
Registra las dosis aplicadas, recomienda las que corresponden según el **Calendario Nacional de
Vacunación** de la República Argentina, gestiona turnos y recordatorios, y le da acceso al médico
tratante cuando el paciente lo autoriza.

Proyecto de diseño UX/UI. Todo lo que hay acá es **prototipo visual** — no hay backend ni
funcionalidad real.

---

## Qué hay en el repo

| Ruta | Qué es |
|---|---|
| `index.html` | Prototipo principal. 8 pantallas navegables en un solo archivo. |
| `version-simple/` | La misma app en una versión visualmente más conservadora. |
| `logo/` | Exploración de marca: 11 rutas distintas, cada una con su manual. |
| `wireframes/` | Wireframes en SVG, listos para importar a Figma. |
| `components/`, `lib/` | Componentes React sueltos, para cuando el proyecto pase a código. |
| `design-system/` | Documento de sistema de diseño generado al inicio. |

Todo se abre directo en el navegador. No requiere instalación ni build.

```bash
# opcional, para servirlo local
python -m http.server 8080
```

---

## Las 8 pantallas

Se navegan con la barra superior del prototipo.

1. **Inicio** — landing
2. **Ingresar** / 3. **Registro** — autenticación
4. **Panel** — cobertura, próximas dosis, racha y asistente
5. **Mi carnet** — historial completo por año
6. **Calendario** — turnos y dosis recomendadas
7. **Centros** — vacunatorios cercanos
8. **Médico** — vista del profesional autorizado

---

## Dirección de diseño

La idea rectora es **"cadena de frío"**: la vacuna vive en frío, y de ahí sale la paleta.

- Fondo casi negro desaturado, plano. Sin degradados de colores flotando.
- El objeto propio del producto —el frasco-ampolla— aporta el color, dibujado en SVG.
- Los datos son la decoración: lecturas en monoespaciada sobre retículas de medición.
- El landing es oscuro e inmersivo; las pantallas de la app son claras y clínicas, porque ahí se lee
  información médica.

### Paleta

| Token | Hex | Uso |
|---|---|---|
| `--abyss` | `#061318` | Fondo del landing |
| `--deep` | `#0A1D24` | Panel lateral, tarjetas oscuras |
| `--celeste` | `#3BB8E8` | Color primario de marca |
| `--vital` | `#3ED9A4` | Dosis aplicada / al día |
| `--amber` | `#FFB443` | Dosis próxima |
| `--urgent` | `#FF6B6B` | Dosis atrasada |
| `--mist` | `#EEF4F7` | Fondo de la app |
| `--text` | `#0C2430` | Texto principal |

**Tipografía:** Inter Tight para todo, JetBrains Mono para fechas, lotes y etiquetas.

**Accesibilidad:** contraste AAA en la mayoría de los pares. Tres combinaciones quedan en AA para
texto grande y están documentadas — `--muted` sobre `--mist` da 4.31:1, y los tonos oscuros de
celeste y verde sobre blanco dan 3.65:1 y 3.41:1. No usarlos en texto chico.

---

## Wireframes

En `wireframes/` hay dos cosas: los `.svg` listos para arrastrar a Figma, y los `.py` que los generan.

Se generan con un script en vez de dibujarse a mano para que las coordenadas se calculen solas y no
haya cajas desalineadas por una cuenta mal hecha.

```bash
cd wireframes
python 04-panel.py
```

Al importarlos a Figma llegan con las secciones ya nombradas como capas y los textos editables.

- Pantallas de app: **1440 × 1024**
- Inicio: **1440 × 4160** (es una landing con scroll, no está pensada para caber en un viewport)

---

## Marca

`logo/index.html` es el punto de entrada; desde ahí se navegan las 11 rutas exploradas. Cada una
tiene su construcción geométrica, variantes, prueba de escala de 64 a 16 px, área de resguardo y
usos incorrectos.

Ninguna está elegida todavía.

---

## Aviso

TuVacuna no reemplaza la consulta ni la indicación de un profesional de la salud. Los datos que
aparecen en el prototipo son de ejemplo.
