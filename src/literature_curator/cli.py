import argparse, json, sys
from .core import chart_svg, curate, demo_works
from .server import serve

TITLES = {"en": "ARA 1330 — Literature Curator (demo, 2026-12-17)",
          "pt": "ARA 1330 — Curador de Literatura (demo, 2026-12-17)",
          "es": "ARA 1330 — Curador de Literatura (demo, 2026-12-17)"}
FOOT = {"en": "{n} of {total} works · diversity {div} · {pages} pages · {hours} reading hours · average score {avg}",
        "pt": "{n} de {total} obras · diversidade {div} · {pages} páginas · {hours} horas de leitura · pontuação média {avg}",
        "es": "{n} de {total} obras · diversidad {div} · {pages} páginas · {hours} horas de lectura · puntuación media {avg}"}


def show(result, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for c in result["selection"]:
        print(f"- {c['title']:<34} {c['author']:<24} {c['year']}  "
              f"{c['genre']:<13} {c['era']:<13} score {c['score']:>5}  "
              f"[{', '.join(c['reasons'])}]")
    print(FOOT.get(lang, FOOT["en"]).format(
        n=result["size"], total=result["catalog_count"],
        div=result["diversity_index"], pages=result["total_pages"],
        hours=result["total_reading_hours"], avg=result["average_score"]))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1330 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1330")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "curate", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(curate(demo_works()), a.lang); return 0
    if a.cmd == "curate":
        if not a.arg:
            print("usage: ara1330 curate exemplo/acervo.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(curate(data["works"], data.get("themes"), data.get("size", 6)),
             a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_works()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
