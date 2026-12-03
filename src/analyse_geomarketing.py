#!/usr/bin/env python3
"""Analyse géomarketing pour l'implantation de points de vente Action.

Script autonome (Python 3 stdlib) exploitant le jeu de données IRIS scoré
(8 833 zones IRIS réparties sur 21 départements français) selon 3 critères
socio-démographiques (activité 25-54 ans, niveau de diplôme, part de femmes),
pour un score composite maximal de 9/9.
"""

from __future__ import annotations

import argparse
import csv
import statistics
from collections import Counter, defaultdict
from pathlib import Path

DEFAULT_CSV = Path(__file__).resolve().parent.parent / "data" / "iris_scoring_action.csv"

DEP_NAMES = {
    "01": "Ain", "02": "Aisne", "03": "Allier", "04": "Alpes-de-Haute-Provence",
    "05": "Hautes-Alpes", "06": "Alpes-Maritimes", "07": "Ardèche", "08": "Ardennes",
    "09": "Ariège", "10": "Aube", "11": "Aude", "12": "Aveyron",
    "13": "Bouches-du-Rhône", "14": "Calvados", "15": "Cantal", "16": "Charente",
    "17": "Charente-Maritime", "18": "Cher", "19": "Corrèze", "21": "Côte-d'Or",
    "974": "La Réunion",
}


def parse_int(val: str) -> int:
    cleaned = (val or "").replace(" ", "").replace("\xa0", "").strip()
    try:
        return int(cleaned)
    except ValueError:
        return 0


def parse_float_fr(val: str) -> float | None:
    cleaned = (val or "").replace("%", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def load_iris(csv_path: Path) -> list[dict]:
    records = []
    with csv_path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter=";"):
            records.append({
                "iris": row["IRIS"],
                "reg": row["REG"],
                "dep": row["DEP"],
                "pop_25_54": parse_int(row["Pop_25_54"]),
                "actif_25_54": parse_int(row["Actif_25_54"]),
                "femmes_25_54": parse_int(row["Femmes_25_54"]),
                "indice_actif": parse_float_fr(row["Indice_Actif_25_54"]),
                "part_bac2": parse_float_fr(row["Part_Bac_plus_2"]),
                "score_act": parse_int(row["Score_Act_Client"]),
                "score_bac": parse_int(row["Score_Niveau_Bac"]),
                "score_fem": parse_int(row["Score_Fem"]),
                "score_final": parse_int(row["Score_Final"]),
            })
    return records


def print_summary(records: list[dict], dep_filter: str | None = None, top_n: int = 10) -> None:
    if dep_filter:
        records = [r for r in records if r["dep"] == dep_filter]
        if not records:
            print(f"Aucune donnée trouvée pour le département '{dep_filter}'.")
            return

    deps_present = sorted(set(r["dep"] for r in records))
    print(f"=== ANALYSE GÉOMARKETING — IMPLANTATION ACTION ({len(records):,} IRIS | {len(deps_present)} dép.) ===\n")

    # 1. Distribution du score final
    dist = Counter(r["score_final"] for r in records)
    print("1. Distribution du Score Final (/9)")
    print("-" * 55)
    for sc in sorted(dist):
        cnt = dist[sc]
        bar = "#" * int(cnt / len(records) * 40)
        print(f"  Score {sc}/9 : {cnt:5d} IRIS ({cnt/len(records)*100:5.1f}%)  {bar}")

    # 2. Classement par département
    by_dep: dict[str, list[dict]] = defaultdict(list)
    for r in records:
        by_dep[r["dep"]].append(r)

    ranked_deps = sorted(
        by_dep.items(),
        key=lambda kv: (sum(1 for x in kv[1] if x["score_final"] == 9), statistics.mean(x["score_final"] for x in kv[1])),
        reverse=True,
    )

    print(f"\n2. Classement des départements les plus porteurs (Top {min(top_n, len(ranked_deps))})")
    print("-" * 82)
    print(f"{'Dép.':<6} {'Nom':<25} {'IRIS':>6} {'Score 9/9':>14} {'Moyenne':>8} {'Pop 25-54':>12}")
    print("-" * 82)
    for dep, sub in ranked_deps[:top_n]:
        c9 = sum(1 for x in sub if x["score_final"] == 9)
        mean_sc = statistics.mean(x["score_final"] for x in sub)
        pop_tot = sum(x["pop_25_54"] for x in sub)
        name = DEP_NAMES.get(dep, "Autre")
        print(f"{dep:<6} {name:<25} {len(sub):>6d} {f'{c9} ({c9/len(sub)*100:.1f}%)':>14} {mean_sc:>8.2f} {pop_tot:>12,d}")

    # 3. Top IRIS prioritaires (Score 9/9 triés par population cible 25-54 ans)
    top_iris = sorted(
        [r for r in records if r["score_final"] == 9],
        key=lambda r: r["pop_25_54"],
        reverse=True,
    )[:top_n]
    print(f"\n3. Top {len(top_iris)} zones IRIS prioritaires (Score 9/9, classées par population 25-54 ans)")
    print("-" * 82)
    print(f"{'Code IRIS':<12} {'Dép.':<6} {'Pop 25-54':>10} {'Actifs':>8} {'Femmes':>8} {'Scores (Act/Bac/Fem)':>22}")
    print("-" * 82)
    for r in top_iris:
        scores_str = f"{r['score_act']} / {r['score_bac']} / {r['score_fem']}"
        print(f"{r['iris']:<12} {r['dep']:<6} {r['pop_25_54']:>10,d} {r['actif_25_54']:>8,d} {r['femmes_25_54']:>8,d} {scores_str:>22}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Scoring géomarketing IRIS pour l'implantation de magasins Action.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Chemin vers le CSV nettoyé.")
    parser.add_argument("--dep", type=str, default=None, help="Filtrer sur un code département (ex. 13, 06, 14).")
    parser.add_argument("--top", type=int, default=10, help="Nombre de résultats à afficher (défaut : 10).")
    args = parser.parse_args()
    records = load_iris(args.csv)
    print_summary(records, dep_filter=args.dep, top_n=args.top)


if __name__ == "__main__":
    main()
