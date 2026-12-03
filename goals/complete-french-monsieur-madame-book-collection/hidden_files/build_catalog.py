#!/usr/bin/env python3
"""Build titles.json (machine catalog) and collection-catalog.md (human catalog)
for the French Monsieur Madame collection goal.
Source: https://fr.wikipedia.org/wiki/Liste_des_personnages_des_Monsieur_Madame (2026-10-18)
"""
import json, os, unicodedata

BASE = os.path.dirname(os.path.abspath(__file__))
GOAL = os.path.dirname(BASE)

MONSIEUR = [
    (1, "Monsieur Chatouille"), (2, "Monsieur Rapide"), (3, "Monsieur Farceur"),
    (4, "Monsieur Glouton"), (5, "Monsieur Rigolo"), (6, "Monsieur Costaud"),
    (7, "Monsieur Grognon"), (8, "Monsieur Curieux"), (9, "Monsieur Nigaud"),
    (10, "Monsieur Rêve"), (11, "Monsieur Bagarreur"), (12, "Monsieur Inquiet"),
    (13, "Monsieur Non"), (14, "Monsieur Heureux"), (15, "Monsieur Incroyable"),
    (16, "Monsieur À l'Envers"), (17, "Monsieur Parfait"), (18, "Monsieur Méli-Mélo"),
    (19, "Monsieur Bruit"), (20, "Monsieur Silence"), (21, "Monsieur Avare"),
    (22, "Monsieur Sale"), (23, "Monsieur Pressé"), (24, "Monsieur Tatillon"),
    (25, "Monsieur Maigre"), (26, "Monsieur Malin"), (27, "Monsieur Malpoli"),
    (28, "Monsieur Endormi"), (29, "Monsieur Grincheux"), (30, "Monsieur Peureux"),
    (31, "Monsieur Étonnant"), (32, "Monsieur Farfelu"), (33, "Monsieur Malchance"),
    (34, "Monsieur Lent"), (35, "Monsieur Neige"), (36, "Monsieur Bizarre"),
    (37, "Monsieur Maladroit"), (38, "Monsieur Joyeux"), (39, "Monsieur Étourdi"),
    (40, "Monsieur Petit"), (41, "Monsieur Bing"), (42, "Monsieur Bavard"),
    (43, "Monsieur Grand"), (44, "Monsieur Courageux"), (45, "Monsieur Atchoum"),
    (46, "Monsieur Gentil"), (47, "Monsieur Mal Élevé"), (48, "Monsieur Génial"),
    (49, "Monsieur Personne"), (50, "Monsieur Formidable"), (51, "Monsieur Aventure"),
    (52, "Monsieur Tranquille"), (53, "Monsieur Mensonge"),
    (54, "Monsieur Poirot", "unpublished_fr"),
]

MADAME = [
    (1, "Madame Autoritaire"), (2, "Madame Tête-En-L'Air"), (3, "Madame Range-Tout"),
    (4, "Madame Catastrophe"), (5, "Madame Acrobate"), (6, "Madame Magie"),
    (7, "Madame Proprette"), (8, "Madame Indécise"), (9, "Madame Petite"),
    (10, "Madame Tout-Va-Bien"), (11, "Madame Tintamarre"), (12, "Madame Timide"),
    (13, "Madame Boute-En-Train"), (14, "Madame Canaille"), (15, "Madame Beauté"),
    (16, "Madame Sage"), (17, "Madame Double"), (18, "Madame Je-Sais-Tout"),
    (19, "Madame Chance"), (20, "Madame Prudente"), (21, "Madame Boulot"),
    (22, "Madame Géniale"), (23, "Madame Oui"), (24, "Madame Pourquoi"),
    (25, "Madame Coquette"), (26, "Madame Contraire"), (27, "Madame Têtue"),
    (28, "Madame En Retard"), (29, "Madame Bavarde"), (30, "Madame Follette"),
    (31, "Madame Bonheur"), (32, "Madame Vedette"), (33, "Madame Vite-Fait"),
    (34, "Madame Casse-Pieds"), (35, "Madame Dodue"), (36, "Madame Risette"),
    (37, "Madame Chipie"), (38, "Madame Farceuse"), (39, "Madame Malchance"),
    (40, "Madame Terreur"), (41, "Madame Princesse"), (42, "Madame Câlin"),
    (43, "Madame Fabuleuse"), (44, "Madame Lumineuse"), (45, "Madame Invention"),
    (46, "Madame Courage"), (47, "Madame Surprise"),
    (48, "Madame Moi-je", "oop"), (49, "Madame Collet-monté", "oop"),
    (50, "Madame Marple", "unpublished_fr"),
]


def norm(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return " ".join(t.lower().replace("-", " ").replace("'", " ").split())


def main():
    universe = []
    for num, title, *rest in MONSIEUR:
        status = rest[0] if rest else "in_print"
        universe.append({"id": f"M{num:02d}", "group": "Monsieur", "num": num,
                         "title": title, "norm": norm(title), "status": status})
    for num, title, *rest in MADAME:
        status = rest[0] if rest else "in_print"
        universe.append({"id": f"F{num:02d}", "group": "Madame", "num": num,
                         "title": title, "norm": norm(title), "status": status})

    # Preserve curated data across rebuilds (build regenerates the universe only)
    existing = {}
    tp = os.path.join(BASE, "titles.json")
    if os.path.exists(tp):
        existing = json.load(open(tp))
    data = {
        "series": "Monsieur Madame (French, Hachette Jeunesse)",
        "source": "https://fr.wikipedia.org/wiki/Liste_des_personnages_des_Monsieur_Madame (2026-10-18)",
        "scope_note": ("Numbered character series only. Excludes the 'Paillettes' "
                       "specials (Monsieur/Madame Noël, Anniversaire, fairy-tale crossovers) "
                       "and the adult parody line."),
        "universe": universe,
        "owned": existing.get("owned", []),
        "owned_lots": existing.get("owned_lots", [
            {"name": "41-book eBay lot (jouetretro80, item 227567468946)",
             "price_cad": 161.88, "price_usd_est": 115.0, "count": 41,
             "note": "Bought 2026-10-18 by wife via Capital One Shopping (~14.5% eBay cashback).",
             "titles": []}
        ]),
        "candidates": existing.get("candidates", []),
        "extras": existing.get("extras", []),
        "resale_pile": existing.get("resale_pile", []),
    }
    with open(os.path.join(BASE, "titles.json"), "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    in_print = [u for u in universe if u["status"] == "in_print"]
    oop = [u for u in universe if u["status"] == "oop"]
    unpub = [u for u in universe if u["status"] == "unpublished_fr"]
    owned_ids = set(data["owned"])
    lines = []
    lines.append("# Collection catalog — Monsieur Madame (French)")
    lines.append("")
    lines.append(f"Universe: {len(universe)} character titles "
                 f"({len(in_print)} in print, {len(oop)} out of print, "
                 f"{len(unpub)} not yet published in French).")
    lines.append("")
    owned_n = len([u for u in in_print if u["norm"] in owned_ids])
    lines.append(f"Owned: {owned_n} numbered titles in the lot "
                 f"(+{len(data.get('extras', []))} bonus themed books).")
    lines.append(f"Needed: {len(in_print) - owned_n} in-print titles.")
    lines.append("")
    lines.append("Status key: ✅ owned · ⬜ needed · 🚫 out of print · 🔜 not yet published in French")
    lines.append("")
    for group in ("Monsieur", "Madame"):
        lines.append(f"## {group}")
        lines.append("")
        lines.append("| # | Title | Status |")
        lines.append("|---|-------|--------|")
        for u in universe:
            if u["group"] != group:
                continue
            if u["id"] in owned_ids:
                st = "✅ owned"
            elif u["status"] == "oop":
                st = "🚫 out of print"
            elif u["status"] == "unpublished_fr":
                st = "🔜 FR unpublished"
            else:
                st = "⬜ needed"
            lines.append(f"| {u['num']} | {u['title']} | {st} |")
        lines.append("")
    extras = data.get("extras", [])
    if extras:
        lines.append("## Bonus — themed books (not part of the numbered series)")
        lines.append("")
        lines.append("French reading material from the lots; not counted toward the numbered collection.")
        lines.append("")
        for e in extras:
            lines.append(f"- {e}")
        lines.append("")
    out = os.path.join(GOAL, "files", "collection-catalog.md")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write("\n".join(lines))
    print(f"wrote titles.json ({len(universe)} titles) and collection-catalog.md")


if __name__ == "__main__":
    main()
