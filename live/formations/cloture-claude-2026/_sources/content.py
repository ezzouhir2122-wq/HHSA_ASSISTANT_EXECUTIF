# -*- coding: utf-8 -*-
"""Contenu partagé : Formation « Travaux de fin d'année avec Claude » (CGNC, Maroc)."""

TITLE = "Travaux de fin d'année avec Claude"
SUBTITLE = "Clôturez plus vite, sans perdre la maîtrise de vos dossiers"
PUBLIC = "Collaborateurs de cabinet comptable déjà initiés à Claude"
EDITION = "Édition Clôture 2026 — exercice clos le 31/12/2026"

DISCLAIMER = (
    "Les taux, seuils et délais cités (IS, cotisation minimale, TVA, 9421, CGI) sont donnés à titre "
    "pédagogique et correspondent à la lecture du CGI en vigueur au moment de la rédaction. "
    "Vérifiez systématiquement la Loi de Finances 2026/2027 et les notes circulaires de la DGI "
    "avant toute déclaration. Claude assiste ; le collaborateur et l'expert-comptable signent."
)

SESSIONS = [
    ("Séance 1", "Samedi 19 décembre", "9h00 – 11h00",
     "Partie 1-A : organisation du dossier, trésorerie et tiers, écritures d'inventaire",
     [("9h00", "Accueil, règles d'or, Projet Claude par dossier"),
      ("9h15", "Cas fil rouge Atlas Négoce : check-list et pièces manquantes"),
      ("9h35", "Rapprochement bancaire et lettrage avec Claude (démo live)"),
      ("10h05", "Écritures d'inventaire : amortissements, provisions, CCA, FNP, stocks"),
      ("10h45", "Exercice 1 en autonomie + questions")]),
    ("Séance 2", "Dimanche 20 décembre", "9h00 – 11h00",
     "Partie 1-B : paie et état 9421, TVA, IS, liasse fiscale, bilan, CPC, tableau de bord",
     [("9h00", "Contrôle paie : livre de paie / comptabilité / 9421"),
      ("9h25", "TVA : rapprochement CA comptable / CA déclaré (régime d'encaissement)"),
      ("9h50", "IS : passage résultat comptable → fiscal, cotisation minimale, acomptes"),
      ("10h20", "Liasse, bilan et CPC CGNC : contrôles de cohérence"),
      ("10h40", "Tableau de bord client en une page + questions")]),
    ("Séance 3", "Mercredi 23 décembre", "18h30 – 21h00",
     "Partie 2 : pièces en vrac de plusieurs sociétés + Kit Clôture (agents, skills)",
     [("18h30", "Le cas des 63 pièces : trier par société et par nature"),
      ("19h05", "Saisir : propositions d'écritures au format import (CSV)"),
      ("19h35", "Prioriser : matrice échéance × risque × volume"),
      ("20h00", "Clôturer : les 6 agents IA et les 10 skills du kit"),
      ("20h40", "Plan d'action personnel, évaluation, attestation")]),
]

OBJECTIFS = [
    "Organiser un dossier de clôture CGNC dans un Projet Claude et obtenir la liste des pièces manquantes en 10 minutes.",
    "Faire produire par Claude un état de rapprochement bancaire, un lettrage et des écritures d'inventaire, puis les contrôler.",
    "Rapprocher paie, comptabilité et état 9421 ; rapprocher CA comptable et CA déclaré à la TVA.",
    "Passer du résultat comptable au résultat fiscal, calculer IS, cotisation minimale et acomptes.",
    "Contrôler la cohérence bilan / CPC / liasse et livrer un tableau de bord client d'une page.",
    "Traiter un lot de pièces en vrac de plusieurs sociétés : trier, saisir, prioriser, clôturer.",
    "Déployer au cabinet les 6 agents, 10 skills et 50 prompts du Kit Clôture 2026.",
]

REGLES_OR = [
    ("Confidentialité d'abord",
     "Loi 09-08 et secret professionnel : anonymisez (raison sociale → « Société A », CIN et RIB masqués) "
     "tant que l'usage de Claude n'est pas couvert par la lettre de mission et la politique du cabinet. "
     "Préférez un compte Claude Team/Enterprise (données non utilisées pour l'entraînement)."),
    ("Un Projet Claude par dossier",
     "Balance N et N-1, grand livre, relevés, note de synthèse N-1 et instructions du dossier dans un seul "
     "Projet. Claude garde le contexte, vous gardez la traçabilité."),
    ("Claude propose, vous validez",
     "Aucune écriture n'est passée, aucune déclaration n'est déposée sans revue humaine. "
     "Chaque sortie de Claude est une proposition de travail, pas une pièce justificative."),
    ("Exiger les calculs et les sources",
     "Demandez toujours le détail du calcul, la référence du compte CGNC et l'article du CGI. "
     "Un chiffre sans calcul se recalcule."),
    ("Contrôler par les totaux",
     "Toute sortie chiffrée doit se boucler : rapprochement à zéro, débit = crédit, "
     "total 9421 = IR retenu, bilan équilibré."),
]

# ---------------------------------------------------------------- Cas fil rouge
CAS_FICHE = [
    ("Société", "ATLAS NÉGOCE SARL (cas fictif)"),
    ("Activité", "Négoce de matériel électrique, Casablanca"),
    ("Capital", "1 000 000 DH — réserve légale actuelle : 60 000 DH"),
    ("Effectif", "8 salariés"),
    ("Chiffre d'affaires 2026", "6 536 000 DH HT (ventes de marchandises, taux TVA 20 %)"),
    ("Régime TVA", "Mensuel, régime de l'encaissement (droit commun)"),
    ("Exercice", "01/01/2026 – 31/12/2026"),
    ("Livrables", "États de synthèse CGNC, liasse fiscale, déclaration IS, 9421, note de synthèse"),
]

# M1 Organisation
PIECES_MANQUANTES = [
    ("Bloquant", "Relevés bancaires BMCE de novembre et décembre", "Rapprochement impossible"),
    ("Bloquant", "Inventaire physique des stocks au 31/12 signé", "Variation de stock et marge"),
    ("Bloquant", "Livre de paie de décembre + bordereaux CNSS", "Charges de personnel et 9421"),
    ("Important", "Contrat de crédit-bail / tableau d'emprunt 2026", "Intérêts courus, dettes"),
    ("Important", "Dossier contentieux client Bennani Électricité", "Provision et déductibilité"),
    ("Important", "Factures fournisseurs de décembre non reçues", "Charges à payer (FNP)"),
    ("Confort", "PV d'AGO 2025 (affectation du résultat)", "Contrôle des capitaux propres"),
]

# M2 Rapprochement bancaire
RAPPRO = {
    "banque": 412_350, "compta": 389_870,
    "banque_items": [("Chèque n° 0045812 émis, non encaissé (fournisseur)", -24_600),
                     ("Chèque n° 0045819 émis, non encaissé (loyer)", -14_000),
                     ("Remise de chèques du 31/12 non créditée", 12_500)],
    "compta_items": [("Frais et commissions bancaires de décembre", -1_180),
                     ("Prélèvement assurance flotte non comptabilisé", -4_940),
                     ("Virement client Sotelec du 30/12 non comptabilisé", 2_500)],
}

# M3 Inventaire  (n°, opération, calcul, débit, crédit, montant)
INVENTAIRE = [
    ("1", "Amortissement camionnette (acquise 01/04/2026, 240 000 HT, 5 ans)",
     "240 000 × 20 % × 9/12", "6193", "2834", 36_000),
    ("2", "Amortissement voiture de tourisme (450 000 TTC, 01/01/2025, 5 ans)",
     "450 000 × 20 %", "6193", "2834", 90_000),
    ("3a", "Reclassement créance douteuse Bennani Électricité (TTC)",
     "Créance litigieuse", "3424", "3421", 120_000),
    ("3b", "Provision 50 % sur la créance HT",
     "100 000 × 50 %", "6196", "3942", 50_000),
    ("4", "Charge constatée d'avance — assurance payée le 01/10/2026 (24 000/an)",
     "24 000 × 9/12", "3491", "6134", 18_000),
    ("5", "Facture non parvenue — honoraires conseil de décembre (HT)",
     "Devis accepté", "6136", "4417", 15_000),
    ("6a", "Annulation du stock initial de marchandises",
     "SI 2026", "6114", "3111", 860_000),
    ("6b", "Constatation du stock final (inventaire physique)",
     "SF 2026", "3111", "6114", 1_040_000),
    ("7", "Facture à établir — livraison du 28/12 non facturée (HT)",
     "BL n° 2026-412", "3427", "7111", 36_000),
    ("8", "Intérêts courus non échus sur emprunt bancaire",
     "Échéancier", "6311", "4493", 7_400),
]

# M4 Paie / 9421
PAIE_9421 = [
    ("IR retenu sur salaires janv.–déc. 2026 (livre de paie)", 186_400),
    ("− IR de décembre 2026, versé en janvier 2027", -18_700),
    ("+ IR de décembre 2025, versé en janvier 2026", 14_200),
    ("= IR versé à la DGI au cours de 2026 (relevés de versement)", 181_900),
]
PAIE_CONTROLES = [
    ("Salaire brut livre de paie = débit 6171", "4 812 000 vs 4 812 000", "OK"),
    ("Charges patronales = débit 6174", "1 012 300 vs 1 009 800", "Écart 2 500 → AMO déc. non comptabilisée"),
    ("IR retenu (9421) = mouvements crédit 44525", "186 400 vs 186 400", "OK"),
    ("Solde 44525 au 31/12 = IR de décembre", "18 700 vs 18 700", "OK"),
    ("Effectif 9421 = effectif CNSS", "8 vs 8", "OK"),
]

# M5 TVA
TVA_RAPPRO = [
    ("CA comptable HT facturé (7111, hors FAE de 36 000)", "6 500 000"),
    ("CA facturé TTC (× 1,20)", "7 800 000"),
    ("+ Créances clients TTC au 01/01/2026", "980 000"),
    ("− Créances clients TTC au 31/12/2026 (hors FAE)", "1 220 000"),
    ("= Encaissements clients TTC 2026", "7 560 000"),
    ("Base HT encaissée (÷ 1,20)", "6 300 000"),
    ("TVA collectée attendue (20 %)", "1 260 000"),
    ("TVA collectée déclarée (12 déclarations)", "1 248 000"),
    ("Écart à justifier", "12 000 (base HT 60 000)"),
]

# M6 IS
IS_PASSAGE = [
    ("Résultat comptable avant impôt", "", 850_000),
    ("Réintégration : amortissement voiture au-delà du plafond 300 000 TTC", "90 000 − 60 000", 30_000),
    ("Réintégration : amendes et majorations (CNSS, DGI)", "Compte 6583", 12_000),
    ("Réintégration : cadeaux > 100 DH TTC l'unité", "Compte 6144", 8_000),
    ("Déduction : dividendes reçus (produits de participation)", "Abattement 100 %", -20_000),
    ("Résultat fiscal", "", 880_000),
]
IS_CALCUL = [
    ("IS théorique : 880 000 × 20 %", "176 000"),
    ("Base cotisation minimale : CA + produits financiers", "6 556 000"),
    ("Cotisation minimale : 6 556 000 × 0,25 %", "16 390"),
    ("IS dû (le plus élevé des deux)", "176 000"),
    ("Acomptes versés en 2026 (4 × 37 500)", "150 000"),
    ("Reliquat à verser avant le 31/03/2027", "26 000"),
    ("Acomptes 2027 (4 × 44 000), 1er acompte au 31/03/2027", "176 000"),
    ("Résultat net comptable : 850 000 − 176 000", "674 000"),
    ("Dotation réserve légale (5 % du RN, plafond 10 % du capital)", "33 700"),
]

# M7 CPC simplifié (libellé, montant, niveau 0=ligne 1=sous-total)
CPC = [
    ("Ventes de marchandises", 6_536_000, 0),
    ("Achats revendus de marchandises (4 780 000 − 180 000 de variation)", -4_600_000, 0),
    ("Marge brute sur ventes en l'état", 1_936_000, 1),
    ("Autres charges externes", -310_000, 0),
    ("Impôts et taxes", -46_000, 0),
    ("Charges de personnel", -560_000, 0),
    ("Dotations d'exploitation (amortissements 156 000 + provisions 50 000)", -206_000, 0),
    ("Résultat d'exploitation", 814_000, 1),
    ("Résultat financier (dividendes 20 000 − intérêts 52 000)", -32_000, 0),
    ("Résultat courant", 782_000, 1),
    ("Résultat non courant (cession 80 000 − amendes 12 000)", 68_000, 0),
    ("Résultat avant impôt", 850_000, 1),
    ("Impôt sur les résultats", -176_000, 0),
    ("Résultat net de l'exercice", 674_000, 1),
]
CONTROLES_LIASSE = [
    "Total actif = total passif (bilan équilibré au dirham près).",
    "Résultat net du CPC = résultat net au passif du bilan (compte 1191 ou 1199).",
    "Résultat fiscal de la déclaration IS = résultat comptable ± tableau de passage.",
    "Dotations aux amortissements du CPC = augmentations du tableau des amortissements.",
    "Variation des capitaux propres = résultat N − dividendes distribués ± apports.",
    "Stock final au bilan = inventaire physique valorisé = écriture 6b.",
    "Total 9421 et honoraires déclarés cohérents avec 6171 et 6136.",
    "CA de la liasse = CA servant de base à la cotisation minimale.",
]

# M8 Tableau de bord
KPIS = [
    ("Chiffre d'affaires HT", "6,54 MDH", "+8,2 % vs 2025"),
    ("Taux de marge brute", "29,6 %", "1 936 / 6 536"),
    ("Excédent brut d'exploitation", "1,02 MDH", "15,6 % du CA"),
    ("Résultat net", "674 kDH", "10,3 % du CA"),
    ("Délai clients (DSO)", "57 jours", "Proche du plafond légal de 60 j"),
    ("Rotation des stocks", "75 jours", "Stock moyen 950 kDH"),
]

# ---------------------------------------------------------------- Partie 2
SOCIETES = [
    ("A", "Atlas Négoce SARL", "Négoce, Casablanca", "TVA mensuelle", "Clôture 31/12"),
    ("B", "Café Zitoun SARL AU", "Restauration, Marrakech", "TVA trimestrielle", "Clôture 31/12"),
    ("C", "Riad BTP SARL", "Travaux, Agadir", "TVA mensuelle", "Clôture 31/12 — contrôle fiscal en cours"),
]
TRI = [
    ("P-001", "A", "Facture achat", "Sotelec", "03/12/2026", "28 800", "4 800", "OK"),
    ("P-002", "B", "Facture achat", "Moulin Atlas", "05/12/2026", "6 600", "600", "TVA 10 % à vérifier"),
    ("P-003", "C", "Relevé bancaire", "CIH", "30/11/2026", "—", "—", "OK"),
    ("P-004", "A", "Facture achat", "Sotelec", "03/12/2026", "28 800", "4 800", "Doublon de P-001"),
    ("P-005", "C", "Facture achat", "Ciments du Sud", "12/12/2026", "96 000", "16 000", "Payée en espèces → art. 11 CGI"),
    ("P-006", "B", "Note de frais", "Gérant", "14/12/2026", "1 250", "—", "Justificatif manquant"),
    ("P-007", "?", "Facture achat", "Électro Home", "16/12/2026", "18 400", "3 067", "Au nom du gérant (personnel ?)"),
    ("P-008", "A", "Facture vente", "Bennani Élec.", "22/11/2025", "120 000", "20 000", "Exercice 2025 — déjà saisie"),
    ("P-009", "C", "Facture achat", "Quincaillerie Souss", "18/12/2026", "4 680", "780", "ICE du fournisseur absent"),
    ("P-010", "B", "Ticket caisse", "—", "—", "—", "—", "Illisible → redemander"),
]
PRIORISATION = [
    ("Riad BTP (C)", "3", "3", "2", "8", "1", "Contrôle fiscal : dossier irréprochable, espèces à régulariser"),
    ("Atlas Négoce (A)", "2", "2", "3", "7", "2", "Volume élevé, TVA mensuelle, client à fort enjeu"),
    ("Café Zitoun (B)", "2", "1", "1", "4", "3", "Faible volume, TVA trimestrielle : à traiter après le 10/01"),
]
SAISIE_CSV = [
    ("ACH", "03/12/2026", "6111", "Sotelec FA-8812 marchandises", "24 000,00", ""),
    ("ACH", "03/12/2026", "34552", "Sotelec FA-8812 TVA 20 %", "4 800,00", ""),
    ("ACH", "03/12/2026", "4411", "Sotelec FA-8812", "", "28 800,00"),
]
METHODE_TSPC = [
    ("T — Trier", "Identifier la société (raison sociale, ICE, IF), la nature de la pièce, l'exercice, le montant. "
     "Écarter doublons, pièces hors exercice et pièces personnelles."),
    ("S — Saisir", "Claude propose les écritures au format d'import du logiciel (CSV) ; "
     "le collaborateur contrôle le compte, la TVA et le tiers avant import."),
    ("P — Prioriser", "Score = échéance + risque + volume (1 à 3 chacun). "
     "Le dossier au score le plus élevé passe en premier."),
    ("C — Clôturer", "Pour chaque société : liste des pièces manquantes, relance client, "
     "puis déroulé de la Partie 1."),
]

# ---------------------------------------------------------------- Kit
AGENTS = [
    ("Agent Tri des pièces",
     "Classe un lot de pièces par société, nature, exercice ; détecte doublons et anomalies.",
     "Lot de pièces (PDF, photos), liste des sociétés du cabinet (raison sociale, ICE, IF)",
     "Tableau de tri + liste d'anomalies + fichier CSV de pré-saisie",
     "Ne jamais affecter une pièce sans ICE ou raison sociale lisible : la classer « À vérifier »."),
    ("Agent Relance client",
     "Transforme la liste des pièces manquantes en relances datées et graduées (J0, J+7, J+14).",
     "Check-list de clôture, pièces reçues, contact client, ton du cabinet",
     "Brouillons d'emails et de messages WhatsApp, calendrier de relance",
     "Brouillons uniquement : aucun envoi sans validation du collaborateur."),
    ("Agent Révision",
     "Revue analytique de la balance N/N-1, contrôles de cohérence, propositions d'écritures d'inventaire.",
     "Balances N et N-1, grand livre, note de synthèse N-1",
     "Feuille de révision par cycle, questions au client, écritures proposées",
     "Chaque écriture proposée est justifiée (calcul + compte CGNC) et marquée « à valider »."),
    ("Agent Fiscalité",
     "Tableau de passage résultat comptable → fiscal, IS, cotisation minimale, acomptes, contrôles TVA et 9421.",
     "Balance définitive, détail des charges sensibles, déclarations TVA de l'année",
     "Tableau de passage commenté, calcul IS, calendrier de paiement, points de vigilance",
     "Cite l'article du CGI pour chaque retraitement ; signale toute incertitude de taux ou de seuil."),
    ("Agent Suivi des dossiers",
     "Tableau de bord de l'avancement de tous les dossiers du cabinet, alertes sur échéances.",
     "Check-lists de clôture de chaque dossier, calendrier fiscal",
     "Tableau RAG (rouge / orange / vert), 3 actions prioritaires de la semaine",
     "Ne modifie pas les statuts : il lit et alerte."),
    ("Agent Gestion de cabinet",
     "Plan de charge de l'équipe, répartition des dossiers, suivi du temps et des honoraires.",
     "Liste des collaborateurs, dossiers, budgets temps",
     "Plan de charge hebdomadaire, alertes de dépassement, compte rendu de réunion",
     "Les décisions d'affectation restent à l'associé."),
]

SKILLS = [
    ("cloture-organisation", "« Organise le dossier [société] »", "Arborescence, check-list, pièces manquantes"),
    ("rapprochement-bancaire", "« Rapproche la banque de [société] au 31/12 »", "État de rapprochement + écritures"),
    ("ecritures-inventaire", "« Propose les écritures d'inventaire »", "Journal d'inventaire justifié"),
    ("controle-paie-9421", "« Contrôle la paie et le 9421 »", "Rapprochement paie / compta / 9421"),
    ("revue-tva", "« Rapproche la TVA de l'année »", "Rapprochement CA, TVA récupérable, écarts"),
    ("calcul-is", "« Calcule l'IS de [société] »", "Tableau de passage, IS, CM, acomptes"),
    ("controles-liasse", "« Contrôle la liasse »", "8 contrôles de cohérence bilan/CPC/liasse"),
    ("tableau-de-bord-client", "« Fais le tableau de bord client »", "Synthèse 1 page + 6 KPI commentés"),
    ("tri-pieces-multi-societes", "« Trie ces pièces »", "Tableau de tri, anomalies, CSV"),
    ("relance-pieces-client", "« Relance [client] pour les pièces »", "Brouillons de relance J0/J+7/J+14"),
]

SKILL_EXEMPLE = """---
name: rapprochement-bancaire
description: Établit l'état de rapprochement bancaire au 31/12 à partir du relevé
  et du grand livre 5141, liste les suspens et propose les écritures.
---
# Rapprochement bancaire (CGNC)
## Entrées
- Relevé bancaire de décembre (PDF ou CSV)
- Grand livre du compte 5141 (export du logiciel)
## Étapes
1. Pointer chaque opération relevé ↔ grand livre (montant + date ± 5 jours).
2. Classer les non-pointés : côté banque (chèques émis non encaissés,
   remises non créditées) / côté compta (frais, prélèvements, virements reçus).
3. Calculer les deux soldes rectifiés : l'écart doit être de 0,00 DH.
4. Proposer les écritures pour les suspens côté compta (comptes CGNC).
## Sortie
Tableau en 2 colonnes + liste des écritures marquées « À VALIDER ».
## Garde-fous
Si l'écart ≠ 0 : ne rien proposer, lister les opérations suspectes."""

PROMPTS = [
    ("Organisation du dossier", [
        "Voici la liste des pièces reçues pour [Société] (exercice 2026). Compare-la à la check-list de clôture jointe et classe les pièces manquantes en Bloquant / Important / Confort, avec l'impact de chacune.",
        "Propose une arborescence de dossier de clôture pour [Société] (sous-dossiers numérotés) et une convention de nommage AAAAMMJJ_Type_Tiers_Montant.",
        "Établis un rétroplanning du 15/12/2026 au 31/03/2027 pour mes 12 dossiers : pièces, révision, TVA de décembre, 9421, IS, liasse. Format tableau.",
        "Compare la balance 2025 et la balance 2026 jointes : liste les 10 comptes aux plus fortes variations (DH et %) et formule une question au client pour chacun.",
        "Résume la note de synthèse 2025 du dossier en 10 points de vigilance pour la clôture 2026.",
    ]),
    ("Trésorerie et tiers", [
        "Voici le relevé bancaire de décembre (CSV) et le grand livre 5141. Établis l'état de rapprochement au 31/12, classe les suspens par nature et propose les écritures. L'écart final doit être 0.",
        "Analyse le compte 3421 : factures non soldées de plus de 90 jours, règlements non affectés, écarts de centimes. Propose le lettrage.",
        "Rédige les lettres de circularisation pour les 5 principaux clients et les 5 principaux fournisseurs avec les soldes au 31/12/2026.",
        "Contrôle le compte caisse 5161 : soldes créditeurs, et règlements en espèces au-delà de 5 000 DH par jour et par fournisseur (art. 11 CGI).",
        "Vérifie les comptes courants d'associés (4463) : solde, intérêts comptabilisés, taux appliqué vs taux maximum déductible publié.",
    ]),
    ("Écritures d'inventaire", [
        "À partir du fichier des immobilisations, calcule les dotations 2026 au prorata temporis et identifie les véhicules de tourisme dépassant le plafond fiscal de 300 000 DH TTC.",
        "Voici la balance âgée clients et les dossiers contentieux. Propose les provisions pour créances douteuses (base HT) et indique leur déductibilité (recours judiciaire).",
        "Repère dans le grand livre 61/71 les charges et produits concernant 2027 et propose les écritures de CCA (3491) et PCA (4491).",
        "Liste les factures de décembre attendues mais non reçues (fournisseurs récurrents) et propose les écritures de FNP (4417) et FAE (3427).",
        "Voici l'inventaire physique valorisé et le stock comptable. Calcule la variation de stock, les écarts d'inventaire et propose les écritures.",
    ]),
    ("Paie et état 9421", [
        "Rapproche le livre de paie annuel avec les comptes 6171, 6174, 4432, 4441 et 44525. Présente les écarts et leur explication probable.",
        "Contrôle que l'IR retenu de l'année = total du 9421 = versements de l'année ± IR de décembre N-1 et N.",
        "Vérifie la complétude du fichier 9421 : CIN, n° CNSS, période travaillée, brut imposable, IR retenu. Liste les lignes incomplètes.",
        "Compare les bordereaux CNSS mensuels avec les comptes 4441 et 6174 et identifie les mois en écart.",
        "Liste les éléments variables de décembre (primes, 13e mois, indemnités) à rattacher à 2026 et propose l'écriture de charges à payer.",
    ]),
    ("TVA", [
        "Rapproche le CA comptable 2026 et le CA déclaré à la TVA en tenant compte du régime de l'encaissement (variation des créances clients). Chiffre l'écart.",
        "Contrôle la TVA récupérable : factures sans ICE, factures non payées, TVA non récupérable (véhicules de tourisme, etc.). Liste les montants à reprendre.",
        "Reconstitue le tableau des 12 déclarations de TVA 2026 (collectée, récupérable, crédit reporté) et vérifie la continuité des crédits.",
        "Calcule le prorata de déduction 2026 de [Société] (opérations taxables et exonérées) et la régularisation à opérer.",
        "Rédige une note de 10 lignes au client expliquant les écarts TVA constatés et les régularisations proposées.",
    ]),
    ("Impôt sur les sociétés", [
        "Établis le tableau de passage du résultat comptable au résultat fiscal 2026 : réintégrations, déductions, référence CGI pour chaque ligne.",
        "Calcule l'IS 2026, la cotisation minimale, le montant dû, le reliquat après acomptes et les 4 acomptes 2027 avec leurs dates.",
        "Passe en revue les comptes 61 et 65 : amendes, cadeaux, dons, charges payées en espèces, charges somptuaires. Liste les réintégrations possibles.",
        "Vérifie les déficits reportables et les amortissements réputés différés : montant, origine, limite de report.",
        "Simule l'IS 2026 avec et sans la provision Bennani pour montrer l'impact fiscal au gérant.",
    ]),
    ("Liasse, bilan et CPC", [
        "Affecte chaque compte de la balance définitive aux postes du bilan CGNC (modèle normal) et signale les comptes non mappés.",
        "Construis le CPC et l'ESG (soldes intermédiaires et CAF) à partir de la balance définitive.",
        "Applique les 8 contrôles de cohérence de la liasse et présente le résultat sous forme OK / Écart.",
        "Rédige les principales rubriques de l'ETIC : méthodes d'évaluation, amortissements, provisions, engagements.",
        "Rédige la note de synthèse du dossier 2026 : faits marquants, points de révision, ajustements, points ouverts.",
    ]),
    ("Tableau de bord", [
        "Calcule les 6 KPI du tableau de bord (CA, marge brute, EBE, résultat net, DSO, rotation des stocks) avec la formule utilisée.",
        "Compare 2026 et 2025 et commente les 5 variations majeures en langage non technique pour le gérant.",
        "Produis une synthèse d'une page pour le gérant : 3 bonnes nouvelles, 3 points d'attention, 3 recommandations.",
        "Calcule le BFR en jours de CA et propose 3 leviers d'amélioration.",
        "Liste les factures fournisseurs payées au-delà de 60 jours et estime l'exposition aux amendes pour retard de paiement (loi 69-21).",
    ]),
    ("Pièces en vrac multi-sociétés", [
        "Voici 63 pièces mélangées. Pour chacune : société (A, B, C ou ?), nature, date, tiers, TTC, TVA, anomalie. Format tableau, identifiant P-001 à P-063.",
        "Dans ce lot, repère les doublons, les pièces hors exercice, les pièces personnelles et les factures sans ICE.",
        "Pour les pièces classées « OK » de la société A, propose les écritures au format CSV : Journal;Date;Compte;Libellé;Débit;Crédit.",
        "Classe les 3 dossiers par priorité avec un score échéance + risque + volume (1 à 3) et justifie l'ordre.",
        "Pour chaque société, rédige la liste des pièces à redemander, prête à envoyer au client.",
    ]),
    ("Gestion de cabinet", [
        "Voici mes 12 dossiers et 3 collaborateurs. Propose un plan de charge du 21/12 au 31/03 en respectant les échéances fiscales.",
        "Construis un tableau de suivi des dossiers : étape, % d'avancement, blocage, prochaine action, échéance, statut RAG.",
        "Rédige le compte rendu de la réunion de clôture avec le client à partir de mes notes brutes.",
        "Rédige une lettre d'affirmation (lettre de représentation) à faire signer par le gérant de [Société].",
        "Fais le retour d'expérience de la clôture : ce qui a pris du temps, ce que Claude a accéléré, ce qu'il faut changer l'an prochain.",
    ]),
]

CHECKLIST = [
    ("1. Organisation", "Projet Claude créé, instructions du dossier rédigées", "P01"),
    ("1. Organisation", "Balances N et N-1, grand livre et note de synthèse N-1 chargés", "P04"),
    ("1. Organisation", "Liste des pièces manquantes envoyée au client", "P01"),
    ("1. Organisation", "Rétroplanning validé par le chef de mission", "P03"),
    ("2. Trésorerie et tiers", "Rapprochement bancaire au 31/12 à écart nul (chaque banque)", "P06"),
    ("2. Trésorerie et tiers", "Caisse contrôlée (pas de solde créditeur, espèces > 5 000 DH)", "P09"),
    ("2. Trésorerie et tiers", "Lettrage clients et fournisseurs à jour", "P07"),
    ("2. Trésorerie et tiers", "Circularisations envoyées et retours rapprochés", "P08"),
    ("2. Trésorerie et tiers", "Comptes courants d'associés contrôlés", "P10"),
    ("3. Inventaire", "Dotations aux amortissements calculées et passées", "P11"),
    ("3. Inventaire", "Provisions clients douteux justifiées (recours judiciaire)", "P12"),
    ("3. Inventaire", "CCA / PCA constatées", "P13"),
    ("3. Inventaire", "FNP / FAE constatées", "P14"),
    ("3. Inventaire", "Stock final = inventaire physique valorisé", "P15"),
    ("3. Inventaire", "Intérêts courus et écarts de conversion", "P14"),
    ("4. Paie et 9421", "Livre de paie = comptes 6171 / 6174", "P16"),
    ("4. Paie et 9421", "IR retenu = 9421 = versements ± décembre", "P17"),
    ("4. Paie et 9421", "Fichier 9421 complet (CIN, CNSS) et déposé", "P18"),
    ("4. Paie et 9421", "CNSS : bordereaux = comptabilité", "P19"),
    ("5. TVA", "CA comptable rapproché du CA déclaré", "P21"),
    ("5. TVA", "TVA récupérable contrôlée (ICE, paiement, exclusions)", "P22"),
    ("5. TVA", "Continuité des crédits de TVA vérifiée", "P23"),
    ("5. TVA", "Prorata de déduction et régularisation", "P24"),
    ("6. IS", "Tableau de passage établi et sourcé (CGI)", "P26"),
    ("6. IS", "IS, cotisation minimale et reliquat calculés", "P27"),
    ("6. IS", "Acomptes 2027 et calendrier communiqués au client", "P27"),
    ("6. IS", "Déficits et ARD suivis", "P29"),
    ("7. Liasse, bilan, CPC", "Balance définitive mappée sur le bilan CGNC", "P31"),
    ("7. Liasse, bilan, CPC", "CPC, ESG et CAF établis", "P32"),
    ("7. Liasse, bilan, CPC", "8 contrôles de cohérence OK", "P33"),
    ("7. Liasse, bilan, CPC", "ETIC rédigé", "P34"),
    ("7. Liasse, bilan, CPC", "Note de synthèse et lettre d'affirmation signées", "P35"),
    ("7. Liasse, bilan, CPC", "Déclaration IS et liasse télédéclarées avant le 31/03/2027", "P27"),
    ("8. Tableau de bord", "6 KPI calculés et commentés", "P36"),
    ("8. Tableau de bord", "Synthèse 1 page remise au gérant", "P38"),
    ("8. Tableau de bord", "Délais de paiement (loi 69-21) revus", "P40"),
    ("9. Clôture cabinet", "Dossier archivé, Projet Claude nettoyé des données sensibles", "P50"),
    ("9. Clôture cabinet", "Retour d'expérience rédigé", "P50"),
]

CALENDRIER = [
    ("Janvier 2027", "TVA de décembre 2026 (régime mensuel) ; versement IR et CNSS de décembre"),
    ("Avant le 1er mars 2027", "État 9421 (traitements et salaires 2026) ; déclaration des honoraires versés à des tiers"),
    ("Avant le 31 mars 2027", "Déclaration du résultat fiscal 2026 + liasse ; paiement du reliquat d'IS ; 1er acompte IS 2027"),
    ("30 juin / 30 sept. / 31 déc. 2027", "2e, 3e et 4e acomptes IS 2027"),
    ("Dans les 6 mois de la clôture", "Approbation des comptes par l'AGO (SARL), affectation du résultat"),
]

EXERCICES = [
    ("Exercice 1 — Rapprochement bancaire",
     ["Société B au 31/12/2026 : solde du relevé 158 200 DH (créditeur) ; solde du compte 5141 : 149 430 DH (débiteur).",
      "Chèque n° 7781 émis le 27/12 (9 800 DH), non encaissé.",
      "Virement client reçu le 26/12 (3 600 DH), non comptabilisé.",
      "Frais de tenue de compte de décembre (420 DH), non comptabilisés.",
      "Remise de chèques du 30/12 (4 210 DH) comptabilisée, absente du relevé.",
      "Travail : établissez l'état de rapprochement et les écritures. Rédigez le prompt utilisé."],
     ["Banque : 158 200 − 9 800 + 4 210 = 152 610 DH.",
      "Compta : 149 430 + 3 600 − 420 = 152 610 DH. Écart nul.",
      "Écritures : D 5141 / C 3421 : 3 600 ; D 6147 (services bancaires) / C 5141 : 420.",
      "Point de vigilance : vérifier que la remise du 30/12 apparaît au relevé de janvier."]),
    ("Exercice 2 — Écritures d'inventaire",
     ["a) Matériel informatique acquis le 01/07/2026 : 36 000 DH HT, amortissement linéaire sur 5 ans.",
      "b) Loyer du 1er trimestre 2027 payé le 28/12/2026 : 30 000 DH.",
      "c) Créance client de 60 000 DH TTC devenue douteuse ; perte probable 40 % ; action en justice engagée.",
      "d) Facture d'électricité de décembre non reçue, estimée à 4 800 DH HT.",
      "Travail : calculs et écritures (comptes CGNC)."],
     ["a) 36 000 × 20 % × 6/12 = 3 600 : D 6193 / C 28355.",
      "b) D 3491 / C 6131 : 30 000 (charge 2027).",
      "c) D 3424 / C 3421 : 60 000 ; provision 50 000 HT × 40 % = 20 000 : D 6196 / C 3942. Déductible : recours judiciaire engagé.",
      "d) D 6125 / C 4417 : 4 800."]),
    ("Exercice 3 — Paie et 9421",
     ["IR retenu de janvier à décembre 2026 selon le livre de paie : 96 000 DH.",
      "IR versé à la DGI au cours de 2026 : 94 300 DH, dont 7 900 DH correspondant à l'IR de décembre 2025.",
      "Solde créditeur du compte 44525 au 31/12/2026 : 9 600 DH.",
      "Travail : quel total doit figurer au 9421 ? Le solde 44525 est-il cohérent ?"],
     ["Total 9421 = IR retenu de l'année = 96 000 DH.",
      "IR de décembre 2026 = 96 000 − (94 300 − 7 900) = 9 600 DH.",
      "Solde 44525 = 9 600 DH : cohérent. Il sera versé en janvier 2027."]),
    ("Exercice 4 — Résultat fiscal et IS",
     ["Résultat comptable avant impôt : 420 000 DH. CA HT : 3 200 000 DH. Produits financiers : 15 000 DH (dividendes).",
      "Amendes fiscales : 6 500 DH. Don à une association non reconnue d'utilité publique : 5 000 DH.",
      "Voiture de tourisme 400 000 DH TTC amortie sur 5 ans (dotation 80 000 DH).",
      "Acomptes IS versés en 2026 : 72 000 DH.",
      "Travail : tableau de passage, IS (taux 20 %), cotisation minimale (0,25 %), reliquat."],
     ["Réintégrations : 6 500 + 5 000 + (80 000 − 60 000) = 31 500. Déduction : 15 000.",
      "Résultat fiscal = 420 000 + 31 500 − 15 000 = 436 500 DH.",
      "IS = 87 300 DH ; CM = 3 215 000 × 0,25 % = 8 037,50 DH ; IS dû = 87 300 DH.",
      "Reliquat = 87 300 − 72 000 = 15 300 DH, à verser avant le 31/03/2027."]),
    ("Exercice 5 — Pièces en vrac",
     ["Reprenez les 10 pièces du tableau de tri de la Partie 2 (P-001 à P-010).",
      "Travail : pour chaque pièce, décidez : saisir, écarter, redemander ou soumettre au gérant. Justifiez."],
     ["Saisir : P-001, P-003, P-005 (avec réintégration potentielle de la charge payée en espèces).",
      "Saisir après vérification : P-002 (taux de TVA), P-009 (ICE à obtenir avant déduction de la TVA).",
      "Écarter : P-004 (doublon), P-008 (exercice 2025, déjà comptabilisée).",
      "Redemander : P-006 (justificatif), P-010 (ticket illisible).",
      "Soumettre au gérant : P-007 (dépense personnelle probable → compte courant d'associé, non déductible)."]),
]

VIDEOS = [
    ("Bloc A — Fondamentaux", [
        "Claude pour la clôture : Projets, fichiers, limites",
        "Confidentialité, loi 09-08 et anonymisation des dossiers",
        "Écrire un prompt de révision fiable (contexte, données, format, contrôle)",
        "Contrôler une sortie de Claude : totaux, sources, recalcul",
    ]),
    ("Bloc B — Partie 1 : un dossier de A à Z", [
        "Organiser le dossier et obtenir la liste des pièces manquantes",
        "Revue analytique de la balance N / N-1",
        "Rapprochement bancaire au 31/12",
        "Clients, fournisseurs, lettrage et circularisation",
        "Caisse, comptes courants d'associés, espèces",
        "Immobilisations et amortissements (plafond véhicules)",
        "Provisions, CCA, PCA, FNP, FAE",
        "Stocks et variation de stocks",
        "Paie : livre de paie vs comptabilité",
        "État 9421 : préparation et contrôles",
        "TVA : rapprochement du CA (régime de l'encaissement)",
        "TVA : récupérable, prorata, régularisations",
        "IS : tableau de passage et retraitements courants",
        "IS : cotisation minimale, acomptes, calendrier",
        "Bilan et CPC au format CGNC, ESG et CAF",
        "Liasse fiscale : contrôles de cohérence et ETIC",
        "Tableau de bord client en une page",
    ]),
    ("Bloc C — Partie 2 : pièces en vrac", [
        "Trier un lot de pièces de plusieurs sociétés",
        "Détecter doublons, pièces personnelles, factures sans ICE",
        "Saisir : du tableau de tri au fichier d'import CSV",
        "Prioriser les dossiers : matrice échéance × risque × volume",
        "Clôturer en série : enchaîner 3 dossiers en une semaine",
    ]),
    ("Bloc D — Le Kit Clôture au cabinet", [
        "Installer les 6 agents IA du kit",
        "Utiliser et adapter les 10 skills",
        "Gestion de cabinet : plan de charge et suivi des dossiers",
        "Retour d'expérience et préparation de la clôture 2027",
    ]),
]

MODELES = [
    ("Modèle 1 — Demande de pièces de clôture (J0)",
     "Objet : Clôture 2026 — pièces à nous transmettre avant le [date]",
     ["Bonjour [Prénom],",
      "Nous démarrons la clôture de l'exercice 2026 de [Société]. Pour respecter l'échéance du 31 mars 2027, "
      "merci de nous transmettre les éléments ci-dessous avant le [date] :",
      "[Liste des pièces, classées Bloquant / Important]",
      "Vous pouvez les déposer dans le dossier partagé [lien] ou répondre à cet email. "
      "Une question ? Je suis joignable au [téléphone].",
      "Bien cordialement,", "[Nom] — [Cabinet]"]),
    ("Modèle 2 — Relance (J+7)",
     "Objet : Relance — clôture 2026 de [Société] : il nous manque [N] pièces",
     ["Bonjour [Prénom],",
      "Merci pour les documents reçus. Pour avancer, il nous manque encore :",
      "[Pièces bloquantes uniquement]",
      "Sans ces éléments, nous ne pourrons pas finaliser le rapprochement bancaire et l'inventaire. "
      "Pouvez-vous nous les envoyer d'ici le [date] ?",
      "Merci d'avance,", "[Nom]"]),
    ("Modèle 3 — Relance finale (J+14)",
     "Objet : Urgent — échéance fiscale du 31 mars 2027",
     ["Bonjour [Prénom],",
      "Malgré nos relances du [date] et du [date], les pièces suivantes ne nous sont pas parvenues : [liste].",
      "Sans retour avant le [date], nous établirons les comptes avec les éléments disponibles et des estimations, "
      "ce qui peut entraîner des régularisations ultérieures. Pouvons-nous caler un appel de 15 minutes cette semaine ?",
      "Bien cordialement,", "[Nom] — [Cabinet]"]),
    ("Modèle 4 — Lettre de circularisation",
     "Objet : Confirmation de solde au 31/12/2026",
     ["Madame, Monsieur,",
      "Dans le cadre de l'arrêté des comptes de [Société], nous vous prions de bien vouloir confirmer directement "
      "à notre cabinet le solde de votre compte dans vos livres au 31/12/2026.",
      "Solde selon nos livres : [montant] DH, [en notre faveur / en votre faveur].",
      "En cas de désaccord, merci de joindre le relevé de compte détaillé.",
      "Bon pour accord — [Société], le gérant", "[Signature et cachet]"]),
    ("Modèle 5 — Lettre d'affirmation",
     "Objet : Lettre d'affirmation — comptes de l'exercice clos le 31/12/2026",
     ["En notre qualité de gérant de [Société], nous confirmons que :",
      "— tous les documents comptables et pièces justificatives ont été mis à votre disposition ;",
      "— toutes les opérations de l'exercice ont été enregistrées ;",
      "— nous n'avons connaissance d'aucun litige, engagement ou événement postérieur à la clôture non communiqué ;",
      "— les stocks au 31/12/2026 ont fait l'objet d'un inventaire physique dont nous attestons la sincérité.",
      "Fait à [ville], le [date]", "[Signature du gérant]"]),
    ("Modèle 6 — Envoi des états de synthèse",
     "Objet : Comptes 2026 de [Société] — états de synthèse et liasse fiscale",
     ["Bonjour [Prénom],",
      "Vous trouverez ci-joint les états de synthèse 2026, la liasse fiscale et le tableau de bord d'une page.",
      "Résultat net : [montant] DH. IS dû : [montant] DH, reliquat à régler avant le 31/03/2027 : [montant] DH.",
      "Acomptes 2027 : [montant] DH par trimestre (31/03, 30/06, 30/09, 31/12).",
      "Merci de nous retourner la lettre d'affirmation signée. Je vous propose un point de restitution le [date].",
      "Bien cordialement,", "[Nom] — [Cabinet]"]),
]

PIEGES = [
    ("Chiffre inventé", "Claude complète un montant manquant", "Exiger « si une donnée manque, écris MANQUANT »"),
    ("Taux obsolète", "Taux IS, TVA ou seuil d'une ancienne LF", "Fournir la LF en vigueur dans le Projet"),
    ("Compte PCG français", "Numéros de comptes du plan français", "Préciser « plan comptable CGNC marocain »"),
    ("Total non bouclé", "Rapprochement ou balance déséquilibrés", "Imposer un contrôle de totaux en fin de réponse"),
    ("Fuite de données", "CIN, RIB, salaires nominatifs", "Anonymiser, compte Team/Enterprise"),
]
