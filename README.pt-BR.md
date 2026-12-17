<p align="center"><img src="assets/demo.gif" alt="ARA 1330 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1330 logo" width="120"></p>

# ARA 1330 — Curador de Literatura

**Estante clássica bordô que seleciona e contextualiza seu acervo de literatura — só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1330/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1330 faz a curadoria de um acervo de literatura: cada obra recebe pontuação por combinação de temas, sua nota de aclamação e extensão; depois uma seleção equilibrada gulosa recompensa abrir uma nova época, origem ou gênero e penaliza repetir autor. Cada obra selecionada ganha uma ficha de contexto — época, gênero, origem, temas, tempo de leitura e os motivos da escolha.

- Interface de estante clássica: a altura da lombada é a pontuação, o contorno dourado é a seleção equilibrada, clique numa lombada para ver a ficha
- Índice de diversidade, total de páginas e horas de leitura da seleção
- Gráfico de estante gerado pelo próprio código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo determinística offline

## Interface

![ARA 1330](assets/print.png)

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

Sem dependências externas. Python 3, só biblioteca padrão.

```bash
./bin/ara1330 demo
./bin/ara1330 curate exemplo/acervo.json
./bin/ara1330 grafico assets/grafico.svg
./bin/ara1330 serve   # http://127.0.0.1:13300
make check
```

## Demo determinística

```text
ARA 1330 — Curador de Literatura (demo, 2026-12-17)
- Hamlet                             William Shakespeare      1603  drama         early         score  75.3  [theme, acclaim, new_era, new_origin, new_genre]
- Dom Casmurro                       Machado de Assis         1899  novel         nineteenth    score  75.2  [theme, acclaim, new_era, new_origin, new_genre]
- The Metamorphosis                  Franz Kafka              1915  novella       modernist     score  67.8  [theme, acclaim, new_era, new_origin, new_genre, compact]
- One Hundred Years of Solitude      Gabriel García Márquez   1967  novel         contemporary  score  73.5  [theme, acclaim, new_era, new_origin]
- The Aleph                          Jorge Luis Borges        1949  short_stories contemporary  score  67.0  [theme, acclaim, new_origin, new_genre]
- The Namesake                       Jhumpa Lahiri            2003  novel         current       score  62.4  [theme, new_era, new_origin]
6 de 12 obras · diversidade 83 · 1585 páginas · 45.3 horas de leitura · pontuação média 70.2
```

## Exemplo de entrada

Veja [`exemplo/acervo.json`](exemplo/acervo.json) — catálogo fixo de 12 clássicos com temas `["memory","identity","love","power"]` e seleção de 6 (data de referência 2026-12-17), totalmente offline. Cada obra: `title`, `author`, `year`, `genre` (`novel`, `novella`, `poetry`, `drama`, `short_stories`, `essay`, `memoir`), `themes`, `origin`, `pages`, `acclaim` (0–10, sua nota).

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1330","porta":13300}` |
| GET | `/api/demo` | curadoria da demo determinística |
| POST | `/api/curate` | curadoria de `{"works":[...],"themes":[...],"size":6}` |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1:13300`, offline, sem telemetria, sem CDN e sem nuvem. Seu acervo nunca sai da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

A pontuação é uma heurística transparente sobre os dados que você fornece (temas 35, aclamação 50, extensão acessível 15, mais bônus de diversidade) — apoio à curadoria, não crítica literária nem cânone. Páginas e notas da demo são ilustrativas e variam por edição e leitor. Não busca catálogos, resenhas nem textos em lugar nenhum.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
