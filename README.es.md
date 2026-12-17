<p align="center"><img src="assets/demo.gif" alt="ARA 1330 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1330 logo" width="120"></p>

# ARA 1330 — Curador de Literatura

**Estantería clásica burdeos que selecciona y contextualiza tu colección de literatura — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1330/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1330 cura una colección de literatura: cada obra recibe una puntuación por coincidencia de temas, tu nota de aclamación y extensión; después una selección equilibrada voraz recompensa abrir una nueva época, origen o género y penaliza repetir autor. Cada obra seleccionada recibe una ficha de contexto: época, género, origen, temas, tiempo de lectura y los motivos de la elección.

- Interfaz de estantería clásica: la altura del lomo es la puntuación, el contorno dorado es la selección equilibrada, haz clic en un lomo para ver su ficha
- Índice de diversidad, total de páginas y horas de lectura de la selección
- Gráfico de estantería generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1330](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1330 demo
./bin/ara1330 curate exemplo/acervo.json
./bin/ara1330 grafico assets/grafico.svg
./bin/ara1330 serve   # http://127.0.0.1:13300
make check
```

## Demo determinista

```text
ARA 1330 — Curador de Literatura (demo, 2026-12-17)
- Hamlet                             William Shakespeare      1603  drama         early         score  75.3  [theme, acclaim, new_era, new_origin, new_genre]
- Dom Casmurro                       Machado de Assis         1899  novel         nineteenth    score  75.2  [theme, acclaim, new_era, new_origin, new_genre]
- The Metamorphosis                  Franz Kafka              1915  novella       modernist     score  67.8  [theme, acclaim, new_era, new_origin, new_genre, compact]
- One Hundred Years of Solitude      Gabriel García Márquez   1967  novel         contemporary  score  73.5  [theme, acclaim, new_era, new_origin]
- The Aleph                          Jorge Luis Borges        1949  short_stories contemporary  score  67.0  [theme, acclaim, new_origin, new_genre]
- The Namesake                       Jhumpa Lahiri            2003  novel         current       score  62.4  [theme, new_era, new_origin]
6 de 12 obras · diversidad 83 · 1585 páginas · 45.3 horas de lectura · puntuación media 70.2
```

## Ejemplo de entrada

Mira [`exemplo/acervo.json`](exemplo/acervo.json): catálogo fijo de 12 clásicos con temas `["memory","identity","love","power"]` y selección de 6 (fecha de referencia 2026-12-17), totalmente sin conexión. Cada obra: `title`, `author`, `year`, `genre` (`novel`, `novella`, `poetry`, `drama`, `short_stories`, `essay`, `memoir`), `themes`, `origin`, `pages`, `acclaim` (0–10, tu nota).

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1330","porta":13300}` |
| GET | `/api/demo` | curaduría de la demo determinista |
| POST | `/api/curate` | curaduría de `{"works":[...],"themes":[...],"size":6}` |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:13300`, sin conexión, sin telemetría, sin CDN y sin nube. Tu colección nunca sale de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

La puntuación es una heurística transparente sobre los datos que aportas (temas 35, aclamación 50, extensión accesible 15, más bonificaciones de diversidad): apoyo a la curaduría, no crítica literaria ni canon. Las páginas y notas de la demo son ilustrativas y varían por edición y lector. No busca catálogos, reseñas ni textos en ningún sitio.

## Licencia

MIT © 2026 allyxzs. Mira [LICENSE](LICENSE).
