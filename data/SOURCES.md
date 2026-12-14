# Sources du corpus

Domaine : **maintenance et sécurité industrielle** (consignation, maintenance, risques machines,
convoyeurs à bande, retours d'expérience d'accidents).

Les documents ne sont **pas** versionnés (`data/corpus/` est dans le `.gitignore`) : ils sont publics
et gratuits, mais leur redistribution n'est pas autorisée. Pour reconstruire le corpus, télécharger
chaque document depuis l'URL indiquée et l'enregistrer sous le nom de la colonne « Fichier ».

Les colonnes « Pages » et « Scanné » sont générées par `python -m scripts.make_sources`.

| Fichier | Titre | Source (URL) | Licence / conditions | Pages | Scanné |
| --- | --- | --- | --- | --- | --- |
| `inrs_ed6109_consignations.pdf` | INRS ED 6109 — Consignations et déconsignations | https://www.inrs.fr/media.html?refINRS=ED+6109 | © INRS · téléchargement gratuit · usage local, non redistribué | 35 | non (3 page(s) sans texte) |
| `cramif_nt11_energies.pdf` | Cramif, note technique n° 11 — Guide pour la prise en compte des risques liés aux énergies | https://cramif.fr/sites/default/files/inline-files/dte-152-guide-prise-en-compte-risques-Energies.pdf | © Cramif · téléchargement gratuit · usage local, non redistribué | 25 | non |
| `inrs_ed6129_interventions_hors_production.pdf` | INRS ED 6129 — Sécurité des machines : modes de fonctionnement, protections neutralisées | https://www.inrs.fr/media.html?refINRS=ED+6129 | © INRS · téléchargement gratuit · usage local, non redistribué | 32 | non (2 page(s) sans texte) |
| `inrs_ed6270_maintenance_conception.pdf` | INRS ED 6270 — Prévention des risques en maintenance : critères à intégrer dès la conception | https://www.inrs.fr/media.html?refINRS=ED+6270 | © INRS · téléchargement gratuit · usage local, non redistribué | 56 | non (14 page(s) sans texte) |
| `inrs_do32_organisation_maintenance.pdf` | INRS, HST n° 262 — Organisation des activités de maintenance : intervenir en sécurité | https://www.inrs.fr/dms/inrs/CataloguePapier/HST/TI-DO-32/do32.pdf | © INRS · téléchargement gratuit · usage local, non redistribué | 35 | non (1 page(s) sans texte) |
| `euosha_fiche96_maintenance_sure.pdf` | EU-OSHA, fiche 96 — La maintenance sûre dans la pratique : facteurs de réussite | https://osha.europa.eu/fr/publications/factsheet-96-safe-maintenance-practice-success-factors | © EU-OSHA · reproduction autorisée avec mention de la source | 2 | non |
| `euosha_efact49_maintenance_carrieres.pdf` | EU-OSHA, E-fact 49 — Maintenance sûre : secteur des carrières | https://osha.europa.eu/fr/publications/e-facts/efact49 | © EU-OSHA · reproduction autorisée avec mention de la source | 13 | non |
| `inrs_ed6122_risques_mecaniques.pdf` | INRS ED 6122 — Prévention des risques mécaniques | https://www.inrs.fr/media.html?refINRS=ED+6122 | © INRS · téléchargement gratuit · usage local, non redistribué | 90 | non (8 page(s) sans texte) |
| `inrs_ed6323_detection_risques_machine.pdf` | INRS ED 6323 — Aide à la détection des risques liés à l'utilisation d'une machine | https://www.inrs.fr/media.html?refINRS=ED+6323 | © INRS · téléchargement gratuit · usage local, non redistribué | 76 | non (4 page(s) sans texte) |
| `inrs_nt68_angles_rentrants_convoyeurs.pdf` | INRS NT 68 — La protection des angles rentrants sur les convoyeurs à bande | https://www.inrs.fr/media.html?refINRS=NT+68 | © INRS · téléchargement gratuit · usage local, non redistribué | 8 | non |
| `inrs_ed959_detection_personnes_convoyeurs.pdf` | INRS ED 959 — Détection de personnes par ondes radioélectriques sur convoyeurs | https://www.inrs.fr/media.html?refINRS=ED+959 | © INRS · téléchargement gratuit · usage local, non redistribué | 11 | non |
| `suva_liste_transporteurs_bande_scan.pdf` | Suva, liste de contrôle 67043 — Transporteurs à bande pour marchandises en vrac | https://www.suva.ch/fr-ch/download/listes-de-controle/transporteurs-a-bande-pour-marchandises-en-vrac/transporteurs-a-bande-pour-marchandises-en-vrac--67043.f | © Suva · téléchargement gratuit · usage local, non redistribué | 4 | oui, scan simulé (`scripts/simulate_scan.py`) |
| `cchst_convoyeurs_securite_scan.pdf` | CCHST — Convoyeurs : sécurité | https://www.cchst.ca/oshanswers/safety_haz/conveyor_safety.pdf | © CCHST · téléchargement gratuit · usage local, non redistribué | 5 | oui, scan simulé (`scripts/simulate_scan.py`) |
| `barpi_synthese_convoyage_2011_2025.pdf` | BARPI — Accidentologie impliquant des équipements de convoyage, 2011-2025 (juin 2026) | https://www.aria.developpement-durable.gouv.fr/ | © BARPI (ministère de la Transition écologique) · utilisation commerciale interdite · non redistribué | 45 | non (1 page(s) sans texte) |
| `barpi_etude_bandes_transporteuses.pdf` | BARPI — Étude : bandes transporteuses (2019) | https://www.aria.developpement-durable.gouv.fr/wp-content/uploads/2019/10/EtudeBARPI-Bandes-transporteuses-VMT-JFB-CV-CR.pdf | © BARPI (ministère de la Transition écologique) · utilisation commerciale interdite · non redistribué | 23 | non |
| `aria_55370_bourrage_convoyeur_carriere.pdf` | Fiche ARIA 55370 — Bourrage au pied d'un convoyeur dans une carrière (page web enregistrée en PDF) | https://aria.developpement-durable.gouv.fr/accident/55370 | © BARPI (ministère de la Transition écologique) · utilisation commerciale interdite · non redistribué | 1 | non |
| `aria_51594_incendie_bande.pdf` | Fiche ARIA 51594 — Incendie d'une bande transporteuse (page web enregistrée en PDF) | https://aria.developpement-durable.gouv.fr/accident/51594 | © BARPI (ministère de la Transition écologique) · utilisation commerciale interdite · non redistribué | 1 | non |
| `cnesst_enquete_ed004189_convoyeur.pdf` | CNESST — Rapport d'enquête ED004189, accident mortel sur un convoyeur | https://www.centredoc.cnesst.gouv.qc.ca/pdf/Enquete/ed004189.pdf | © CNESST · téléchargement gratuit · usage local, non redistribué | 31 | non |
| `irsst_r442_bilan_convoyeurs.pdf` | IRSST R-442 — Sécurité des convoyeurs à courroie : généralités et guide du concepteur | https://www.irsst.qc.ca/en/publications-tools/publication/i/100175/n/belt-conveyor-safety-general-information-protection-against-phenomena-designer-s-guide-r-442 | © IRSST · téléchargement gratuit · usage local, non redistribué | 121 | non (7 page(s) sans texte) |

**Total : 19 documents, 614 pages.**
