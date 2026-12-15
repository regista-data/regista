"""Détecte le type d'un dépôt de job Regista : dbt, notebook ou python (sujet p.5).

Usage : python scripts/detect.py <chemin_du_depot>

- Exactement une règle correspond : affiche le type, code de sortie 0.
- Aucune ou plusieurs : message explicite qui liste les types détectés, code de sortie 1.
"""

import argparse
import sys
from pathlib import Path

# Une règle par type : les fichiers qui doivent TOUS exister à la racine du dépôt.
# Ordre alphabétique : le message d'erreur liste les types dans cet ordre.
JOB_TYPES = {
    "dbt": ["dbt_project.yml"],
    "notebook": ["main.ipynb"],
    "python": ["requirements.txt", "app/main.py"],
}

NO_TYPE = (
    "regista: aucun type détecté - il faut à la racine dbt_project.yml (dbt), "
    "main.ipynb (notebook) ou requirements.txt + app/main.py (python)."
)


def has_all_files(context: Path, required_files: list[str]) -> bool:
    """Vrai si chaque fichier requis existe dans le dépôt."""
    for file in required_files:
        if not (context / file).is_file():
            return False
    return True


def detect_job_type(context: Path) -> str:
    if not context.is_dir():
        raise ValueError(f"regista: le contexte n'est pas un répertoire valide : {context}")

    detected = []
    for job_type, required_files in JOB_TYPES.items():
        if has_all_files(context, required_files):
            detected.append(job_type)

    if len(detected) == 0:
        raise ValueError(NO_TYPE)

    if len(detected) > 1:
        # Format du sujet p.5 :
        # regista: 2 types détectés (dbt, python) — un dépôt doit correspondre à exactement un type.
        raise ValueError(
            f"regista: {len(detected)} types détectés ({', '.join(detected)}) — "
            "un dépôt doit correspondre à exactement un type."
        )

    return detected[0]


def main() -> None:
    parser = argparse.ArgumentParser(description="Détecte le type d'un dépôt Regista.")
    parser.add_argument("context", type=Path, help="Chemin vers la racine du dépôt à analyser.")
    args = parser.parse_args()

    try:
        print(detect_job_type(args.context.resolve()))
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
