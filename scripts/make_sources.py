"""Génère data/SOURCES.md à partir des métadonnées ci-dessous et des PDF du corpus."""

import logging
from pathlib import Path

import pymupdf

logger = logging.getLogger(__name__)

CORPUS_DIR = Path("data/corpus")
OUTPUT = Path("data/SOURCES.md")
MIN_CHARS = 50  # même seuil que le parser : en dessous, la page est considérée comme scannée

INRS = "© INRS · téléchargement gratuit · usage local, non redistribué"
BARPI = "© BARPI (ministère de la Transition écologique) · utilisation commerciale interdite · non redistribué"
EUOSHA = "© EU-OSHA · reproduction autorisée avec mention de la source"

# fichier : (titre, URL, licence)
DOCUMENTS = {
    # A. Consignation
    "inrs_ed6109_consignations.pdf": (
        "INRS ED 6109 — Consignations et déconsignations",
        "https://www.inrs.fr/media.html?refINRS=ED+6109",
        INRS,
    ),
    "cramif_nt11_energies.pdf": (
        "Cramif, note technique n° 11 — Guide pour la prise en compte des risques liés aux énergies",
        "https://cramif.fr/sites/default/files/inline-files/dte-152-guide-prise-en-compte-risques-Energies.pdf",
        "© Cramif · téléchargement gratuit · usage local, non redistribué",
    ),
    # B. Maintenance
    "inrs_ed6129_interventions_hors_production.pdf": (
        "INRS ED 6129 — Sécurité des machines : modes de fonctionnement, protections neutralisées",
        "https://www.inrs.fr/media.html?refINRS=ED+6129",
        INRS,
    ),
    "inrs_ed6270_maintenance_conception.pdf": (
        "INRS ED 6270 — Prévention des risques en maintenance : critères à intégrer dès la conception",
        "https://www.inrs.fr/media.html?refINRS=ED+6270",
        INRS,
    ),
    "inrs_do32_organisation_maintenance.pdf": (
        "INRS, HST n° 262 — Organisation des activités de maintenance : intervenir en sécurité",
        "https://www.inrs.fr/dms/inrs/CataloguePapier/HST/TI-DO-32/do32.pdf",
        INRS,
    ),
    "euosha_fiche96_maintenance_sure.pdf": (
        "EU-OSHA, fiche 96 — La maintenance sûre dans la pratique : facteurs de réussite",
        "https://osha.europa.eu/fr/publications/factsheet-96-safe-maintenance-practice-success-factors",
        EUOSHA,
    ),
    "euosha_efact49_maintenance_carrieres.pdf": (
        "EU-OSHA, E-fact 49 — Maintenance sûre : secteur des carrières",
        "https://osha.europa.eu/fr/publications/e-facts/efact49",
        EUOSHA,
    ),
    # C. Risques machines
    "inrs_ed6122_risques_mecaniques.pdf": (
        "INRS ED 6122 — Prévention des risques mécaniques",
        "https://www.inrs.fr/media.html?refINRS=ED+6122",
        INRS,
    ),
    "inrs_ed6323_detection_risques_machine.pdf": (
        "INRS ED 6323 — Aide à la détection des risques liés à l'utilisation d'une machine",
        "https://www.inrs.fr/media.html?refINRS=ED+6323",
        INRS,
    ),
    # D. Convoyeurs
    "inrs_nt68_angles_rentrants_convoyeurs.pdf": (
        "INRS NT 68 — La protection des angles rentrants sur les convoyeurs à bande",
        "https://www.inrs.fr/media.html?refINRS=NT+68",
        INRS,
    ),
    "inrs_ed959_detection_personnes_convoyeurs.pdf": (
        "INRS ED 959 — Détection de personnes par ondes radioélectriques sur convoyeurs",
        "https://www.inrs.fr/media.html?refINRS=ED+959",
        INRS,
    ),
    "suva_liste_transporteurs_bande_scan.pdf": (
        "Suva, liste de contrôle 67043 — Transporteurs à bande pour marchandises en vrac",
        "https://www.suva.ch/fr-ch/download/listes-de-controle/transporteurs-a-bande-pour-marchandises-en-vrac/transporteurs-a-bande-pour-marchandises-en-vrac--67043.f",
        "© Suva · téléchargement gratuit · usage local, non redistribué",
    ),
    "cchst_convoyeurs_securite_scan.pdf": (
        "CCHST — Convoyeurs : sécurité",
        "https://www.cchst.ca/oshanswers/safety_haz/conveyor_safety.pdf",
        "© CCHST · téléchargement gratuit · usage local, non redistribué",
    ),
    # E. Retours d'expérience
    "barpi_synthese_convoyage_2011_2025.pdf": (
        "BARPI — Accidentologie impliquant des équipements de convoyage, 2011-2025 (juin 2026)",
        "https://www.aria.developpement-durable.gouv.fr/",
        BARPI,
    ),
    "barpi_etude_bandes_transporteuses.pdf": (
        "BARPI — Étude : bandes transporteuses (2019)",
        "https://www.aria.developpement-durable.gouv.fr/wp-content/uploads/2019/10/EtudeBARPI-Bandes-transporteuses-VMT-JFB-CV-CR.pdf",
        BARPI,
    ),
    "aria_55370_bourrage_convoyeur_carriere.pdf": (
        "Fiche ARIA 55370 — Bourrage au pied d'un convoyeur dans une carrière (page web enregistrée en PDF)",
        "https://aria.developpement-durable.gouv.fr/accident/55370",
        BARPI,
    ),
    "aria_51594_incendie_bande.pdf": (
        "Fiche ARIA 51594 — Incendie d'une bande transporteuse (page web enregistrée en PDF)",
        "https://aria.developpement-durable.gouv.fr/accident/51594",
        BARPI,
    ),
    # F. Québec
    "cnesst_enquete_ed004189_convoyeur.pdf": (
        "CNESST — Rapport d'enquête ED004189, accident mortel sur un convoyeur",
        "https://www.centredoc.cnesst.gouv.qc.ca/pdf/Enquete/ed004189.pdf",
        "© CNESST · téléchargement gratuit · usage local, non redistribué",
    ),
    "irsst_r442_bilan_convoyeurs.pdf": (
        "IRSST R-442 — Sécurité des convoyeurs à courroie : généralités et guide du concepteur",
        "https://www.irsst.qc.ca/en/publications-tools/publication/i/100175/n/belt-conveyor-safety-general-information-protection-against-phenomena-designer-s-guide-r-442",
        "© IRSST · téléchargement gratuit · usage local, non redistribué",
    ),
}

# Scans fabriqués avec scripts/simulate_scan.py (les autres scans éventuels sont d'origine)
SIMULATED_SCANS = {"suva_liste_transporteurs_bande_scan.pdf", "cchst_convoyeurs_securite_scan.pdf"}

HEADER = """# Sources du corpus

Domaine : **maintenance et sécurité industrielle** (consignation, maintenance, risques machines,
convoyeurs à bande, retours d'expérience d'accidents).

Les documents ne sont **pas** versionnés (`data/corpus/` est dans le `.gitignore`) : ils sont publics
et gratuits, mais leur redistribution n'est pas autorisée. Pour reconstruire le corpus, télécharger
chaque document depuis l'URL indiquée et l'enregistrer sous le nom de la colonne « Fichier ».

Les colonnes « Pages » et « Scanné » sont générées par `python -m scripts.make_sources`.

| Fichier | Titre | Source (URL) | Licence / conditions | Pages | Scanné |
| --- | --- | --- | --- | --- | --- |
"""


def scan_status(name: str, pdf: pymupdf.Document) -> str:
    """Dit si le document est un scan simulé, un scan d'origine ou un PDF texte."""
    if name in SIMULATED_SCANS:
        return "oui, scan simulé (`scripts/simulate_scan.py`)"
    empty = sum(len(page.get_text().strip()) < MIN_CHARS for page in pdf)
    if empty == len(pdf):
        return "oui, scan d'origine"
    if empty > 0:
        return f"non ({empty} page(s) sans texte)"
    return "non"


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)-8s | %(message)s")
    on_disk = {p.name for p in CORPUS_DIR.glob("*.pdf")}

    for name in sorted(on_disk - DOCUMENTS.keys()):
        logger.warning("Fichier du corpus absent de la liste (nom à corriger ?) : %s", name)
    for name in sorted(DOCUMENTS.keys() - on_disk):
        logger.warning("Document listé mais introuvable dans data/corpus : %s", name)

    rows, total_pages = [], 0
    for name, (title, url, licence) in DOCUMENTS.items():
        if name not in on_disk:
            continue
        with pymupdf.open(CORPUS_DIR / name) as pdf:
            pages, status = len(pdf), scan_status(name, pdf)
        total_pages += pages
        rows.append(f"| `{name}` | {title} | {url} | {licence} | {pages} | {status} |")

    footer = f"\n**Total : {len(rows)} documents, {total_pages} pages.**\n"
    OUTPUT.write_text(HEADER + "\n".join(rows) + "\n" + footer, encoding="utf-8")
    logger.info("%s écrit : %d documents, %d pages", OUTPUT, len(rows), total_pages)


if __name__ == "__main__":
    main()
