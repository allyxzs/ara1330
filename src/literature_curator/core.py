"""Core of ARA 1330 Literature Curator.

Scores works by theme fit, curator acclaim and length, then greedily
builds a balanced selection that rewards new eras, origins and genres
and penalizes repeating an author. Every selected work gets a context
card (era, genre, origin, themes, reading time, reasons).
"""
from collections import Counter
from xml.sax.saxutils import escape

GENRES = {"novel", "novella", "poetry", "drama", "short_stories", "essay", "memoir"}
DEFAULT_THEMES = ["memory", "identity", "love", "power"]
DEFAULT_SIZE = 6


def era_of(year):
    y = int(year)
    if y < 1700:
        return "early"
    if y < 1800:
        return "enlightenment"
    if y < 1900:
        return "nineteenth"
    if y < 1946:
        return "modernist"
    if y < 2000:
        return "contemporary"
    return "current"


def validate(works):
    if not works:
        raise ValueError("no works")
    seen = set()
    for w in works:
        if not w.get("title") or not w.get("author"):
            raise ValueError("work without title or author")
        if w["title"] in seen:
            raise ValueError(f"duplicate title: {w['title']}")
        seen.add(w["title"])
        if w.get("genre") not in GENRES:
            raise ValueError(f"unknown genre: {w.get('genre')}")
        if not (0 < int(w["year"]) <= 2100):
            raise ValueError(f"bad year: {w['title']}")
        if int(w["pages"]) <= 0:
            raise ValueError(f"bad pages: {w['title']}")
        if not (0 <= float(w.get("acclaim", 5)) <= 10):
            raise ValueError(f"acclaim out of 0-10: {w['title']}")
        if not isinstance(w.get("themes", []), list):
            raise ValueError(f"themes must be a list: {w['title']}")


def score_work(work, themes):
    """0-100: acclaim 50 + theme fit 35 + approachable length 15."""
    wanted = [t.lower() for t in themes]
    have = [t.lower() for t in work.get("themes", [])]
    overlap = len(set(wanted) & set(have))
    theme_pts = 35.0 * overlap / len(wanted) if wanted else 17.5
    acclaim_pts = float(work.get("acclaim", 5)) * 5.0
    length_pts = 15.0 * (1 - min(int(work["pages"]), 900) / 900)
    return {
        "score": round(acclaim_pts + theme_pts + length_pts, 1),
        "theme_overlap": overlap,
        "matched_themes": sorted(set(wanted) & set(have)),
    }


def context_card(work, themes, reasons):
    s = score_work(work, themes)
    return {
        "title": work["title"], "author": work["author"],
        "year": int(work["year"]), "genre": work["genre"],
        "origin": work.get("origin", ""), "pages": int(work["pages"]),
        "themes": list(work.get("themes", [])),
        "era": era_of(work["year"]),
        "century": (int(work["year"]) - 1) // 100 + 1,
        "reading_hours": round(int(work["pages"]) / 35, 1),
        "score": s["score"], "matched_themes": s["matched_themes"],
        "reasons": reasons,
    }


def curate(works, themes=None, size=DEFAULT_SIZE):
    validate(works)
    themes = list(themes) if themes else list(DEFAULT_THEMES)
    size = max(1, min(int(size), len(works)))
    pool = []
    for w in works:
        s = score_work(w, themes)
        pool.append((w, s["score"], s))
    chosen, chosen_titles = [], set()
    eras, origins, genres, authors = set(), set(), set(), Counter()
    while len(chosen) < size:
        best = None
        for w, base, s in pool:
            if w["title"] in chosen_titles:
                continue
            bonus, reasons = 0.0, []
            if s["theme_overlap"]:
                reasons.append("theme")
            if float(w.get("acclaim", 5)) >= 9:
                reasons.append("acclaim")
            if era_of(w["year"]) not in eras:
                bonus += 8; reasons.append("new_era")
            if w.get("origin", "") not in origins:
                bonus += 6; reasons.append("new_origin")
            if w["genre"] not in genres:
                bonus += 6; reasons.append("new_genre")
            if int(w["pages"]) <= 150:
                reasons.append("compact")
            penalty = 12 * authors[w["author"]]
            effective = round(base + bonus - penalty, 1)
            key = (effective, base, -int(w["year"]), w["title"])
            if best is None or key > best[0]:
                best = (key, w, effective, reasons)
        _, w, effective, reasons = best
        card = context_card(w, themes, reasons)
        card["effective_score"] = effective
        chosen.append(card)
        chosen_titles.add(w["title"])
        eras.add(era_of(w["year"])); origins.add(w.get("origin", ""))
        genres.add(w["genre"]); authors[w["author"]] += 1
    ranked = sorted(
        (context_card(w, themes, []) for w in works),
        key=lambda c: (-c["score"], c["year"], c["title"]))
    diversity = round(100 * (len(eras) + len(origins) + len(genres)) / (3 * size))
    return {
        "agent": "ara1330", "date": "2026-12-17",
        "themes": themes, "size": size,
        "catalog_count": len(works),
        "year_span": [min(int(w["year"]) for w in works),
                      max(int(w["year"]) for w in works)],
        "selected_eras": sorted(eras), "selected_origins": sorted(origins),
        "selected_genres": sorted(genres),
        "diversity_index": diversity,
        "total_pages": sum(c["pages"] for c in chosen),
        "total_reading_hours": round(sum(c["reading_hours"] for c in chosen), 1),
        "average_score": round(sum(c["score"] for c in chosen) / size, 1),
        "by_genre": dict(sorted(Counter(w["genre"] for w in works).items())),
        "selection": chosen,
        "ranked": ranked,
    }


def demo_works():
    return [
        {"title": "Hamlet", "author": "William Shakespeare", "year": 1603,
         "genre": "drama", "themes": ["power", "death", "identity"],
         "origin": "England", "pages": 342, "acclaim": 9.7},
        {"title": "Don Quixote", "author": "Miguel de Cervantes", "year": 1605,
         "genre": "novel", "themes": ["identity", "adventure", "illusion"],
         "origin": "Spain", "pages": 863, "acclaim": 9.5},
        {"title": "Pride and Prejudice", "author": "Jane Austen", "year": 1813,
         "genre": "novel", "themes": ["love", "society", "identity"],
         "origin": "England", "pages": 432, "acclaim": 9.2},
        {"title": "Leaves of Grass", "author": "Walt Whitman", "year": 1855,
         "genre": "poetry", "themes": ["identity", "nature", "freedom"],
         "origin": "United States", "pages": 624, "acclaim": 8.8},
        {"title": "Dom Casmurro", "author": "Machado de Assis", "year": 1899,
         "genre": "novel", "themes": ["love", "memory", "jealousy"],
         "origin": "Brazil", "pages": 256, "acclaim": 9.4},
        {"title": "The Metamorphosis", "author": "Franz Kafka", "year": 1915,
         "genre": "novella", "themes": ["identity", "alienation", "family"],
         "origin": "Bohemia", "pages": 55, "acclaim": 9.0},
        {"title": "Mrs Dalloway", "author": "Virginia Woolf", "year": 1925,
         "genre": "novel", "themes": ["memory", "identity", "time"],
         "origin": "England", "pages": 296, "acclaim": 8.9},
        {"title": "The Aleph", "author": "Jorge Luis Borges", "year": 1949,
         "genre": "short_stories", "themes": ["time", "memory", "illusion"],
         "origin": "Argentina", "pages": 224, "acclaim": 9.4},
        {"title": "One Hundred Years of Solitude",
         "author": "Gabriel García Márquez", "year": 1967,
         "genre": "novel", "themes": ["memory", "family", "power"],
         "origin": "Colombia", "pages": 417, "acclaim": 9.6},
        {"title": "The Hour of the Star", "author": "Clarice Lispector",
         "year": 1977, "genre": "novella",
         "themes": ["identity", "poverty", "language"],
         "origin": "Brazil", "pages": 96, "acclaim": 9.1},
        {"title": "Beloved", "author": "Toni Morrison", "year": 1987,
         "genre": "novel", "themes": ["memory", "family", "freedom"],
         "origin": "United States", "pages": 324, "acclaim": 9.3},
        {"title": "The Namesake", "author": "Jhumpa Lahiri", "year": 2003,
         "genre": "novel", "themes": ["identity", "family", "migration"],
         "origin": "India", "pages": 291, "acclaim": 8.7},
    ]


SPINE_COLORS = ["#7f1d3a", "#9f1239", "#b45309", "#5b2333", "#881337",
                "#a16207", "#6d28d9", "#7c2d12", "#be123c", "#854d0e",
                "#701a3a", "#93335c"]


def chart_svg(works, themes=None, size=DEFAULT_SIZE):
    """Classic bookshelf: one spine per work, height = score, gold = selected."""
    result = curate(works, themes, size)
    selected = {c["title"] for c in result["selection"]}
    ordered = sorted(works, key=lambda w: (int(w["year"]), w["title"]))
    n = len(ordered)
    slot = 780 / max(n, 1)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Literature bookshelf by score">',
           '<rect width="880" height="460" fill="#1a050c"/>',
           '<text x="40" y="46" font-family="Georgia,serif" font-size="24" font-weight="700" fill="#fdf2e3">ARA 1330 — The curated shelf (spine height = score)</text>']
    for i, w in enumerate(ordered):
        s = score_work(w, result["themes"])["score"]
        h = 90 + s / 100 * 230
        x = 50 + i * slot + 4
        width = slot - 10
        y = 392 - h
        color = SPINE_COLORS[i % len(SPINE_COLORS)]
        stroke = "#e8b34b" if w["title"] in selected else "#3a0a18"
        sw = 4 if w["title"] in selected else 1
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{h:.1f}" rx="5" fill="{color}" stroke="{stroke}" stroke-width="{sw}"/>')
        out.append(f'<rect x="{x:.1f}" y="{y + 14:.1f}" width="{width:.1f}" height="4" fill="#e8b34b" opacity="0.85"/>')
        out.append(f'<rect x="{x:.1f}" y="{392 - 22:.1f}" width="{width:.1f}" height="4" fill="#e8b34b" opacity="0.85"/>')
        cx = x + width / 2
        out.append(f'<text x="{cx:.1f}" y="416" text-anchor="middle" font-family="monospace" font-size="12" fill="#f3c6d3">{int(w["year"])}</text>')
        out.append(f'<text x="{cx:.1f}" y="{y - 8:.1f}" text-anchor="middle" font-family="monospace" font-size="12" font-weight="700" fill="#fdf2e3">{s:.0f}</text>')
        out.append(f'<title>{escape(w["title"])} — {escape(w["author"])}</title>')
    out.append('<rect x="34" y="392" width="812" height="14" rx="4" fill="#4a2410"/>')
    out.append('<rect x="34" y="406" width="812" height="6" rx="3" fill="#2e1508"/>')
    out.append('<text x="40" y="442" font-family="monospace" font-size="13" fill="#e8b34b">gold outline = balanced selection</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
