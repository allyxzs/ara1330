import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from literature_curator.core import (chart_svg, context_card, curate,
                                     demo_works, era_of, score_work)
from literature_curator.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


def work(title, author="A", year=1900, genre="novel", themes=("memory",),
         origin="Brazil", pages=200, acclaim=8.0):
    return {"title": title, "author": author, "year": year, "genre": genre,
            "themes": list(themes), "origin": origin, "pages": pages,
            "acclaim": acclaim}


class TestCurator(unittest.TestCase):
    def test_demo_selection_is_balanced(self):
        r = curate(demo_works())
        self.assertEqual(r["catalog_count"], 12)
        self.assertEqual(r["size"], 6)
        self.assertEqual(r["year_span"], [1603, 2003])
        self.assertEqual(len(r["selected_eras"]), 5)
        self.assertEqual(len(r["selected_origins"]), 6)
        self.assertEqual(len(r["selected_genres"]), 4)
        self.assertEqual(r["diversity_index"], 83)
        self.assertEqual(r["total_pages"], 1585)
        titles = [c["title"] for c in r["selection"]]
        self.assertEqual(titles[0], "Hamlet")
        self.assertIn("Dom Casmurro", titles)
        # no author repeats in the balanced selection
        authors = [c["author"] for c in r["selection"]]
        self.assertEqual(len(authors), len(set(authors)))

    def test_score_components(self):
        base = work("X", themes=["memory", "love"], pages=0 + 1, acclaim=10)
        s = score_work(base, ["memory", "identity", "love", "power"])
        self.assertEqual(s["theme_overlap"], 2)
        self.assertEqual(s["matched_themes"], ["love", "memory"])
        self.assertAlmostEqual(s["score"], 50 + 17.5 + 15 * (1 - 1 / 900),
                               places=1)
        no_theme = score_work(work("Y", themes=["war"]), ["memory"])
        self.assertEqual(no_theme["theme_overlap"], 0)
        short = score_work(work("S", pages=90), ["memory"])["score"]
        long = score_work(work("L", pages=900), ["memory"])["score"]
        self.assertGreater(short, long)

    def test_diversity_bonus_and_author_penalty(self):
        works = [
            work("Same Author One", author="Repeat", year=1850,
                 genre="novel", origin="Brazil", acclaim=9.0),
            work("Same Author Two", author="Repeat", year=1860,
                 genre="novel", origin="Brazil", acclaim=9.0),
            work("Far Away Poems", author="Other", year=2001,
                 genre="poetry", origin="Japan", acclaim=8.6),
        ]
        r = curate(works, ["memory"], size=2)
        titles = [c["title"] for c in r["selection"]]
        self.assertEqual(titles, ["Same Author One", "Far Away Poems"])
        self.assertIn("new_era", r["selection"][1]["reasons"])
        self.assertIn("new_genre", r["selection"][1]["reasons"])

    def test_era_and_context_card(self):
        self.assertEqual(era_of(1603), "early")
        self.assertEqual(era_of(1750), "enlightenment")
        self.assertEqual(era_of(1899), "nineteenth")
        self.assertEqual(era_of(1925), "modernist")
        self.assertEqual(era_of(1967), "contemporary")
        self.assertEqual(era_of(2003), "current")
        card = context_card(demo_works()[4], ["memory"], ["theme"])
        self.assertEqual(card["title"], "Dom Casmurro")
        self.assertEqual(card["century"], 19)
        self.assertEqual(card["reading_hours"], 7.3)
        self.assertEqual(card["matched_themes"], ["memory"])

    def test_size_clamped_and_custom_themes(self):
        r = curate(demo_works(), ["love"], size=99)
        self.assertEqual(r["size"], 12)
        r2 = curate(demo_works(), ["love", "jealousy"], size=3)
        self.assertEqual(r2["selection"][0]["title"], "Dom Casmurro")

    def test_errors(self):
        with self.assertRaises(ValueError):
            curate([])
        with self.assertRaises(ValueError):
            curate([work("X", genre="comic")])
        with self.assertRaises(ValueError):
            curate([work("X"), work("X", author="B")])
        with self.assertRaises(ValueError):
            curate([work("X", acclaim=11)])
        with self.assertRaises(ValueError):
            curate([work("X", pages=0)])
        with self.assertRaises(ValueError):
            curate([dict(work("X"), title="")])

    def test_chart_deterministic(self):
        svg = chart_svg(demo_works())
        self.assertEqual(svg, chart_svg(demo_works()))
        self.assertIn("Dom Casmurro", svg)
        self.assertIn("gold outline = balanced selection", svg)
        self.assertIn("#e8b34b", svg)

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage",
                       "ara1330-lang", 'data-lang="en"', 'data-lang="pt"',
                       'data-lang="es"', 'lang="en"']:
            self.assertIn(needle, PAGE)
        keys = ["title", "subtitle", "shelf", "shelfhint", "indicators",
                "catalog", "selected", "diversity", "pages", "hours",
                "avgscore", "cards", "try", "tryhint", "curate", "limits",
                "score", "reading", "ok", "err",
                "genre_novel", "genre_poetry", "genre_drama",
                "era_early", "era_modernist", "era_current",
                "reason_theme", "reason_new_era", "reason_compact"]
        for key in keys:
            self.assertEqual(
                len(re.findall(r"(?<![A-Za-z_])" + key + r":['\"]", PAGE)), 3, key)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png",
                         "assets/grafico.svg", "13300"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/acervo.json"),
                  encoding="utf-8") as fh:
            data = json.load(fh)
        r = curate(data["works"], data["themes"], data["size"])
        self.assertEqual(r["catalog_count"], 12)
        self.assertEqual(r["diversity_index"], 83)


if __name__ == "__main__":
    unittest.main()
