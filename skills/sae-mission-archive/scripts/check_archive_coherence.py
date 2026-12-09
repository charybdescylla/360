#!/usr/bin/env python3
"""Contrôle de cohérence archive de mission <-> scénario naïf (heuristique, à confirmer à la main).

Usage:
    python3 check_archive_coherence.py <archive_dir> <scenario.md|scenario.pdf>

Récursif : l'archive peut être À PLAT ou organisée en sous-dossiers (ex. un par intervenant).

Sortie : deux listes à examiner
    - ORPHELINS  : fichiers de l'archive dont aucun mot-clé distinctif n'apparaît dans le scénario
                   (ressource potentiellement hors module -> « fait tache »).
    - PENDANTES  : mentions fichier (mot.mp4|.pdf|.docx|.mp3) du scénario sans fichier correspondant
                   dans l'archive (référence qui n'existe pas).

Note : la comparaison est INSENSIBLE AUX ACCENTS (normalisation NFD). Sans ça, « défis » (scénario)
ne matche pas `defis` (nom de fichier) -> faux orphelin.
"""
import sys, re, unicodedata
from pathlib import Path

GENERIC = {
    "laicite", "laicity", "le", "la", "les", "des", "de", "du", "et", "au", "aux", "un", "une",
    "en", "dans", "sur", "contexte", "ressource", "ressources", "cours", "module", "video",
    "videos", "pdf", "docx", "mp4", "mp3", "etude", "cas", "fichier", "mission", "scenario",
    "asynchrone", "2025", "2026",
}


def strip_accents(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def read_scenario(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        import fitz  # pymupdf
        with fitz.open(path) as d:
            return "\n".join(p.get_text() for p in d)
    return path.read_text(encoding="utf-8", errors="ignore")


def tokens(name: str):
    stem = strip_accents(re.sub(r"\.[a-z0-9]+$", "", name.lower(), flags=re.I))
    parts = re.split(r"[^a-z0-9]+", stem)
    return {p for p in parts if len(p) >= 4 and p not in GENERIC}


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", strip_accents(s.lower())).strip("_")


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    archive = Path(sys.argv[1])
    scenario = strip_accents(read_scenario(Path(sys.argv[2])).lower())

    files = [f for f in archive.rglob("*") if f.is_file()]   # récursif (sous-dossiers = intervenants)
    archive_norm = {norm(f.name) for f in files}

    orphelins = []
    for f in files:
        toks = tokens(f.name)
        if toks and not any(t in scenario for t in toks):
            orphelins.append(str(f.relative_to(archive)))

    pendantes = []
    for m in re.finditer(r"[a-z0-9_\-]+\.(?:mp4|mp3|pdf|docx)", scenario):
        name = m.group(0)
        if norm(name) not in archive_norm:
            pendantes.append(name)

    print(f"Archive : {archive}  ({len(files)} fichiers)")
    print(f"Scenario: {sys.argv[2]}\n")
    print(f"ORPHELINS (absents du scénario — à vérifier) : {len(orphelins)}")
    for o in sorted(orphelins):
        print("   -", o)
    print(f"\nPENDANTES (citées dans le scénario, absentes de l'archive) : {len(pendantes)}")
    for p in sorted(set(pendantes)):
        print("   -", p)
    if not orphelins and not pendantes:
        print("\n[OK] aucune incohérence détectée (heuristique).")
    else:
        print("\n[ATTENTION] confirmer à la main : le scénario peut citer une ressource par son TITRE")
        print("            (pas son nom de fichier) -> un 'orphelin' peut être un faux positif.")


if __name__ == "__main__":
    main()
