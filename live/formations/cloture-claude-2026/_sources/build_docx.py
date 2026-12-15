# -*- coding: utf-8 -*-
import sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from content import *

NAVY = RGBColor(0x1F, 0x2A, 0x44)
ORANGE = RGBColor(0xE0, 0x58, 0x18)
GREY = RGBColor(0x55, 0x5B, 0x66)
OUT = sys.argv[1]

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for side in ("left_margin", "right_margin"):
    setattr(sec, side, Cm(2.2))
sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)

st = doc.styles["Normal"]
st.font.name = "Calibri"; st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
st.paragraph_format.space_after = Pt(5)
st.paragraph_format.line_spacing = 1.12
for name, size, color in (("Heading 1", 20, NAVY), ("Heading 2", 14, ORANGE), ("Heading 3", 11.5, NAVY)):
    h = doc.styles[name]
    h.font.name = "Calibri"; h.font.size = Pt(size); h.font.bold = True; h.font.color.rgb = color
    h.element.rPr.rFonts.set(qn("w:asciiTheme"), "") if False else None
    rf = h.element.rPr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); h.element.rPr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(a), "Calibri")
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    h.paragraph_format.space_before = Pt(16 if name == "Heading 1" else 12)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)


def cell_borders(table, color="D9D9D9"):
    tbl = table._tbl
    tblPr = tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), color)
        b.append(e)
    tblPr.append(b)


def cell_margins(table, m=80):
    tblPr = table._tbl.tblPr
    cm = OxmlElement("w:tblCellMar")
    for side in ("top", "bottom", "left", "right"):
        e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), str(m if side in ("top", "bottom") else 110)); e.set(qn("w:type"), "dxa")
        cm.append(e)
    tblPr.append(cm)


def set_widths(t, widths):
    t.autofit = False
    tblPr = t._tbl.tblPr
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(int(sum(widths) * 567))); tw.set(qn("w:type"), "dxa")
    for old in tblPr.findall(qn("w:tblW")): tblPr.remove(old)
    tblPr.append(tw)
    for gc, w in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(w * 567)))
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)


def para(text="", bold=False, italic=False, size=None, color=None, align=None, after=None, style=None):
    p = doc.add_paragraph(style=style)
    if text:
        add_runs(p, text, bold, italic, size, color)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p


def add_runs(p, text, bold=False, italic=False, size=None, color=None):
    # **gras** inline
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part: continue
        r = p.add_run(part)
        r.bold = bold or (i % 2 == 1); r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    return p


def bullets(items, style="List Bullet"):
    if style == "List Number":
        for i, it in enumerate(items, 1):
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.8); p.paragraph_format.first_line_indent = Cm(-0.6)
            p.paragraph_format.space_after = Pt(3); add_runs(p, f"{i}.  " + it)
        return
    for it in items:
        p = doc.add_paragraph(style=style); add_runs(p, it)
        p.paragraph_format.space_after = Pt(3)


def table(header, rows, widths=None, total_rows=(), font=9.5, align_right=()):
    t = doc.add_table(rows=1, cols=len(header))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_borders(t); cell_margins(t)
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]; c.text = ""
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(font); r.font.color.rgb = RGBColor(255, 255, 255)
        shade(c, "1F2A44")
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]; p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(v)); r.font.size = Pt(font)
            if ri in total_rows: r.bold = True; shade(cells[i], "FBE3D6")
            elif ri % 2 == 1: shade(cells[i], "F5F6F8")
            if i in align_right: p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    # repeat header
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    if widths:
        set_widths(t, widths)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def box(title, lines, fill="FFF4EC", edge="E05818", mono=False):
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_margins(t, 120)
    tblPr = t._tbl.tblPr; b = OxmlElement("w:tblBorders")
    for e_ in ("top", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{e_}"); e.set(qn("w:val"), "nil"); b.append(e)
    e = OxmlElement("w:left"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "24"); e.set(qn("w:color"), edge); b.append(e)
    tblPr.append(b)
    c = t.rows[0].cells[0]; shade(c, fill); set_widths(t, [16.6])
    trPr = t.rows[0]._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
    p = c.paragraphs[0]
    if title:
        r = p.add_run(title); r.bold = True; r.font.size = Pt(10); r.font.color.rgb = ORANGE if edge == "E05818" else NAVY
        p = c.add_paragraph()
    for i, ln in enumerate(lines):
        if i: p = c.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        if mono:
            r = p.add_run(ln); r.font.name = "Courier New"; r.font.size = Pt(8.5)
        else:
            add_runs(p, ln, size=10)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def prompt_box(text, label="PROMPT"):
    box(label, [text], fill="EEF1F6", edge="1F2A44")


def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def fmt(n):
    s = f"{abs(n):,.0f}".replace(",", " ")
    return ("− " if n < 0 else "") + s


# Footer with page number
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run(f"{TITLE} — Kit Clôture 2026   |   page "); r.font.size = Pt(8); r.font.color.rgb = GREY
for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    run = fp.add_run(); run.font.size = Pt(8); run.font.color.rgb = GREY
    if kind:
        f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), kind); run._r.append(f)
    else:
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = txt; run._r.append(it)

# ===================================================================== Couverture
para("", after=60)
para("FORMATION", bold=True, size=12, color=ORANGE, after=4)
para(TITLE, bold=True, size=30, color=NAVY, after=6)
para(SUBTITLE, size=15, color=GREY, after=24)
para(PUBLIC, bold=True, size=11, color=NAVY, after=2)
para(EDITION, size=11, color=GREY, after=30)
box("Ce document contient", [
    "Le guide complet de la formation : déroulé des 3 séances live et programme des 30 vidéos.",
    "**Partie 1** — Clôturer un dossier de A à Z au format CGNC, sur un cas fil rouge chiffré.",
    "**Partie 2** — Pièces en vrac de plusieurs sociétés : trier, saisir, prioriser, clôturer.",
    "**Le Kit Clôture 2026** — 6 agents IA, 10 skills, 50 prompts, check-list, 6 modèles de courriers.",
    "**Le dossier d'entraînement** — 5 exercices avec corrigés.",
])
para("", after=40)
para("HHSA Agency — Workflows agentiques pour cabinets et PME", italic=True, size=9, color=GREY)
page_break()

# ===================================================================== Sommaire
doc.add_heading("Sommaire", 1)
for line in ["1. Présentation de la formation", "2. Les règles d'or de Claude en cabinet",
             "3. Partie 1 — Clôturer un dossier de A à Z (format CGNC)",
             "     M1 Organisation · M2 Trésorerie et tiers · M3 Écritures d'inventaire · M4 Paie et 9421",
             "     M5 TVA · M6 IS · M7 Liasse, bilan et CPC · M8 Tableau de bord",
             "4. Partie 2 — Pièces en vrac de plusieurs sociétés",
             "5. Le Kit Clôture 2026 : 6 agents, 10 skills, 50 prompts, check-list",
             "6. Modèles de courriers (Word)", "7. Dossier d'entraînement et corrigés",
             "8. Programme des 30 vidéos", "9. Calendrier fiscal, pièges à éviter, suivi et attestation"]:
    para(line, size=11, after=4)
para("")
box("Avertissement", [DISCLAIMER])
page_break()

# ===================================================================== 1 Présentation
doc.add_heading("1. Présentation de la formation", 1)
para("La clôture concentre en trois mois la moitié de la charge annuelle d'un cabinet : pièces incomplètes, "
     "relances, révision, déclarations, liasses. Cette formation montre comment confier à Claude la préparation "
     "du travail — tri, rapprochements, calculs, brouillons — pour que le collaborateur se concentre sur le "
     "jugement et la validation.")
doc.add_heading("Public et prérequis", 2)
bullets([f"**Public** : {PUBLIC}.",
         "**Prérequis** : savoir créer une conversation et un Projet dans Claude, joindre un fichier, maîtriser la tenue comptable CGNC.",
         "**Matériel** : abonnement Claude (non inclus), ordinateur, accès aux balances d'un dossier anonymisé."])
doc.add_heading("Objectifs pédagogiques", 2)
para("À l'issue de la formation, le participant est capable de :")
bullets(OBJECTIFS, "List Number")
doc.add_heading("Format", 2)
table(["Élément", "Détail"], [
    ("Séances en direct", "3 séances : sam. 19 et dim. 20 déc. (9h–11h), mer. 23 déc. (18h30–21h)"),
    ("Vidéos", "30 vidéos de 30 minutes, accès 48 mois"),
    ("Kit Clôture 2026", "6 agents IA, 10 skills, 50 prompts, check-list Excel, modèles Word"),
    ("Entraînement", "Dossier fil rouge + 5 exercices corrigés"),
    ("Suivi", "3 séances de questions-réponses en janvier 2027"),
    ("Validation", "Attestation de participation"),
], widths=[4.5, 12])
doc.add_heading("Déroulé des 3 séances live", 2)
for s, jour, h, theme, agenda in SESSIONS:
    doc.add_heading(f"{s} — {jour}, {h}", 3)
    para(theme, italic=True, color=GREY)
    table(["Heure", "Séquence"], agenda, widths=[2.2, 14.3])

# ===================================================================== 2 Règles d'or
page_break()
doc.add_heading("2. Les règles d'or de Claude en cabinet", 1)
for i, (t_, d) in enumerate(REGLES_OR, 1):
    doc.add_heading(f"Règle {i} — {t_}", 3)
    para(d)
doc.add_heading("Structure d'un Projet Claude « dossier client »", 2)
table(["Élément du Projet", "Contenu"], [
    ("Nom", "CLOT2026 — Société A (anonymisé)"),
    ("Instructions", "Tu es collaborateur senior d'un cabinet marocain. Plan comptable CGNC, CGI en vigueur, montants en DH. "
                     "Si une donnée manque, écris MANQUANT. Termine chaque réponse chiffrée par un contrôle des totaux."),
    ("Fichiers", "Balance N et N-1, grand livre, relevés bancaires, livre de paie, déclarations TVA, note de synthèse N-1"),
    ("Conversations", "Une conversation par cycle : trésorerie, inventaire, paie, TVA, IS, liasse"),
], widths=[4, 12.5])
doc.add_heading("La structure d'un bon prompt de révision", 2)
table(["Bloc", "Exemple"], [
    ("Rôle", "Tu es réviseur dans un cabinet d'expertise comptable marocain."),
    ("Contexte", "Société A, négoce, exercice 2026, TVA mensuelle à l'encaissement."),
    ("Données", "Relevé de décembre (CSV) et grand livre 5141 joints."),
    ("Tâche", "Établis l'état de rapprochement au 31/12 et propose les écritures."),
    ("Format", "Tableau en deux colonnes, puis liste d'écritures Débit / Crédit / Montant."),
    ("Contrôle", "L'écart final doit être 0,00 DH ; sinon liste les opérations suspectes."),
], widths=[3, 13.5])

# ===================================================================== 3 Partie 1
page_break()
doc.add_heading("3. Partie 1 — Clôturer un dossier de A à Z (format CGNC)", 1)
para("Toute la Partie 1 suit un même dossier, chiffré de bout en bout : chaque montant d'un module se retrouve "
     "dans les modules suivants, jusqu'au CPC et au tableau de bord.")
doc.add_heading("Le cas fil rouge", 2)
table(["Élément", "Donnée"], CAS_FICHE, widths=[4.5, 12])

# M1
doc.add_heading("M1 — Organisation du dossier", 2)
para("**Objectif** : en 10 minutes, savoir ce qui manque et ce qui bloque.")
prompt_box("Voici la liste des pièces reçues pour Atlas Négoce (exercice 2026) et notre check-list de clôture. "
           "Classe les pièces manquantes en Bloquant / Important / Confort et indique l'impact de chacune sur la clôture. "
           "Format tableau.")
para("**Résultat obtenu (extrait)**", color=NAVY)
table(["Priorité", "Pièce manquante", "Impact"], PIECES_MANQUANTES, widths=[2.5, 8, 6])
box("Le geste du collaborateur", ["Vérifier que la liste est complète au regard du dossier permanent, puis transmettre "
    "le tableau à l'agent Relance client (modèle 1). Temps constaté : 10 minutes au lieu de 45."])

# M2
doc.add_heading("M2 — Trésorerie et tiers", 2)
doc.add_heading("Cas : rapprochement bancaire au 31/12/2026", 3)
prompt_box("Voici le relevé BMCE de décembre (CSV) et le grand livre 5141. Pointe les opérations, classe les suspens "
           "côté banque et côté compta, calcule les deux soldes rectifiés et propose les écritures. L'écart doit être 0.")
R = RAPPRO
rows = [("Solde du relevé au 31/12", fmt(R["banque"]), "Solde du compte 5141", fmt(R["compta"]))]
n = max(len(R["banque_items"]), len(R["compta_items"]))
for i in range(n):
    b = R["banque_items"][i] if i < len(R["banque_items"]) else ("", None)
    c = R["compta_items"][i] if i < len(R["compta_items"]) else ("", None)
    rows.append((b[0], fmt(b[1]) if b[1] is not None else "", c[0], fmt(c[1]) if c[1] is not None else ""))
sb = R["banque"] + sum(v for _, v in R["banque_items"]); sc = R["compta"] + sum(v for _, v in R["compta_items"])
assert sb == sc
rows.append(("Solde rectifié", fmt(sb), "Solde rectifié", fmt(sc)))
table(["Côté banque", "DH", "Côté comptabilité", "DH"], rows, widths=[5.6, 2.5, 5.9, 2.5],
      total_rows=(len(rows) - 1,), align_right=(1, 3))
para("**Écritures proposées par Claude (à valider)**", color=NAVY)
table(["Débit", "Crédit", "Libellé", "Montant"], [
    ("6147", "5141", "Frais bancaires décembre", "1 180"),
    ("6134", "5141", "Prélèvement assurance flotte", "4 940"),
    ("5141", "3421", "Virement client Sotelec 30/12", "2 500"),
], widths=[2, 2, 9.5, 3], align_right=(3,))
doc.add_heading("Autres contrôles du cycle", 3)
bullets(["**Lettrage 3421 / 4411** : Claude isole les factures de plus de 90 jours et les règlements non affectés.",
         "**Caisse 5161** : aucun solde créditeur ; repérage des règlements en espèces au-delà de 5 000 DH par jour et par fournisseur (déductibilité, art. 11 CGI).",
         "**Circularisation** : lettres générées pour les 5 premiers clients et fournisseurs (modèle 4).",
         "**Comptes courants d'associés** : intérêts comptabilisés et taux maximum déductible."])

# M3
doc.add_heading("M3 — Écritures d'inventaire", 2)
prompt_box("À partir du fichier des immobilisations, de la balance âgée clients, des contrats d'assurance, de l'inventaire "
           "physique et des bons de livraison de décembre, propose le journal d'inventaire 2026 d'Atlas Négoce. "
           "Pour chaque écriture : calcul, compte débité, compte crédité (CGNC), montant. Marque chaque ligne « À VALIDER ».")
table(["N°", "Opération", "Calcul", "Débit", "Crédit", "Montant"],
      [(a, b, c, d, e, fmt(f)) for a, b, c, d, e, f in INVENTAIRE],
      widths=[0.9, 6.6, 3.3, 1.4, 1.4, 2.4], font=8.5, align_right=(5,))
box("Points de vigilance soulevés par Claude", [
    "Écriture 2 : la voiture de tourisme dépasse le plafond fiscal de 300 000 DH TTC → 30 000 DH à réintégrer (voir M6).",
    "Écriture 3b : la provision n'est déductible que si un recours judiciaire est engagé dans les 12 mois suivant l'exercice de constitution. Vérifier l'assignation.",
    "Écriture 5 : la TVA sera comptabilisée à réception de la facture.",
    "Écritures 6a/6b : variation de stock de 180 000 DH (diminue les achats revendus).",
])

# M4
doc.add_heading("M4 — Paie et état 9421", 2)
para("L'état 9421 récapitule, salarié par salarié, les rémunérations et l'IR retenu de l'année. Il se dépose avant le "
     "1er mars 2027. Le contrôle clé : l'IR déclaré doit se rapprocher des versements effectués.")
prompt_box("Voici le livre de paie annuel, les comptes 6171, 6174, 4441 et 44525, et les quittances de versement de l'IR 2026. "
           "Rapproche paie, comptabilité et 9421. Explique chaque écart.")
table(["Rapprochement de l'IR", "DH"], [(a, fmt(b)) for a, b in PAIE_9421], widths=[13, 3.5],
      total_rows=(3,), align_right=(1,))
table(["Contrôle", "Valeurs", "Conclusion"], PAIE_CONTROLES, widths=[6.2, 4.3, 6])
box("Ce que le collaborateur décide", ["L'écart de 2 500 DH sur les charges patronales correspond à l'AMO de décembre : "
    "charge à payer D 6174 / C 4441. Le fichier 9421 peut être généré avec un total IR de 186 400 DH."])

# M5
doc.add_heading("M5 — TVA", 2)
para("Au Maroc, le régime de droit commun est celui de l'**encaissement** : la TVA collectée suit les encaissements, "
     "pas la facturation. Le rapprochement doit donc intégrer la variation des créances clients.")
prompt_box("Rapproche le CA comptable 2026 d'Atlas Négoce et la TVA collectée déclarée sur les 12 déclarations, "
           "en tenant compte du régime de l'encaissement. Chiffre l'écart et propose 3 pistes d'explication.")
table(["Étape", "DH"], TVA_RAPPRO, widths=[12, 4.5], total_rows=(len(TVA_RAPPRO) - 1,), align_right=(1,))
para("**Pistes d'explication proposées par Claude** : un encaissement de 72 000 DH TTC reçu fin décembre non déclaré ; "
     "une vente exonérée ou à un autre taux ; une erreur de saisie dans une déclaration. Le collaborateur vérifie "
     "les encaissements de décembre : la régularisation se fera sur la déclaration de décembre (janvier 2027).")
bullets(["**TVA récupérable** : facture sans ICE du fournisseur, facture non payée, véhicule de tourisme → à exclure.",
         "**Continuité** : le crédit de TVA reporté d'un mois doit se retrouver au mois suivant."])

# M6
doc.add_heading("M6 — Impôt sur les sociétés", 2)
prompt_box("Établis le tableau de passage du résultat comptable au résultat fiscal 2026 d'Atlas Négoce, puis calcule l'IS, "
           "la cotisation minimale, le reliquat après acomptes et les acomptes 2027. Cite l'article du CGI pour chaque retraitement.")
table(["Retraitement", "Calcul / compte", "DH"], [(a, b, fmt(c)) for a, b, c in IS_PASSAGE],
      widths=[9.5, 3.8, 3.2], total_rows=(0, len(IS_PASSAGE) - 1), align_right=(2,))
table(["Calcul", "DH"], IS_CALCUL, widths=[12.5, 4], total_rows=(3, 5), align_right=(1,))
box("Rappels (à vérifier sur la LF en vigueur)", [
    "Taux d'IS 2026 : 20 % pour un bénéfice net inférieur à 100 MDH (barème proportionnel issu de la LF 2023).",
    "Cotisation minimale : 0,25 % de la base (CA, autres produits d'exploitation, produits financiers), minimum 3 000 DH.",
    "Déclaration du résultat fiscal et liasse : dans les 3 mois de la clôture, soit le 31/03/2027.",
])

# M7
doc.add_heading("M7 — Liasse fiscale, bilan et CPC", 2)
prompt_box("À partir de la balance définitive après écritures d'inventaire, construis le CPC au format CGNC "
           "(exploitation, financier, courant, non courant, impôt, résultat net), puis applique les 8 contrôles de cohérence de la liasse.")
table(["Compte de produits et charges (simplifié)", "DH"], [(a, fmt(b)) for a, b, _ in CPC], widths=[12.5, 4],
      total_rows=tuple(i for i, (_, _, l) in enumerate(CPC) if l == 1), align_right=(1,))
doc.add_heading("Les 8 contrôles de cohérence", 3)
bullets(CONTROLES_LIASSE, "List Number")

# M8
doc.add_heading("M8 — Tableau de bord client", 2)
prompt_box("Calcule les 6 indicateurs du tableau de bord d'Atlas Négoce avec leur formule, puis rédige pour le gérant "
           "3 bonnes nouvelles, 3 points d'attention et 3 recommandations, en langage non technique.")
table(["Indicateur", "Valeur 2026", "Commentaire"], KPIS, widths=[5, 3.5, 8])
box("Synthèse proposée au gérant (extrait)", [
    "**Bonne nouvelle** : la marge brute tient à près de 30 % malgré la hausse des achats.",
    "**Point d'attention** : vos clients paient à 57 jours, proche du plafond légal de 60 jours ; un client douteux pèse 120 000 DH.",
    "**Recommandation** : relance systématique à J+45 et acompte de 30 % pour les nouveaux clients.",
])

# ===================================================================== 4 Partie 2
page_break()
doc.add_heading("4. Partie 2 — Pièces en vrac de plusieurs sociétés", 1)
para("Le 10 décembre, un client gérant de trois sociétés dépose 63 pièces dans un seul dossier partagé : photos "
     "WhatsApp, PDF, relevés. Aucune n'est classée. Objectif : traiter le lot en une matinée.")
table(["Code", "Société", "Activité", "TVA", "Particularité"], SOCIETES, widths=[1.3, 4, 3.8, 3, 4.4])
doc.add_heading("La méthode T-S-P-C", 2)
table(["Étape", "Ce que fait Claude, ce que vérifie le collaborateur"], METHODE_TSPC, widths=[3, 13.5])
doc.add_heading("Étape 1 — Trier", 3)
prompt_box("Voici 63 pièces et la fiche des 3 sociétés (raison sociale, ICE, IF). Pour chaque pièce : société (A, B, C ou ?), "
           "nature, tiers, date, TTC, TVA, anomalie. Ne devine jamais une société : si l'ICE ou la raison sociale sont illisibles, écris « ? ».")
table(["Pièce", "Soc.", "Nature", "Tiers", "Date", "TTC", "TVA", "Anomalie / statut"], TRI,
      widths=[1.3, 0.9, 2.3, 2.5, 2, 1.6, 1.3, 4.6], font=8, align_right=(5, 6))
doc.add_heading("Étape 2 — Saisir", 3)
para("Pour les pièces « OK », Claude produit un fichier au format d'import du logiciel. Exemple pour P-001 :")
table(["Journal", "Date", "Compte", "Libellé", "Débit", "Crédit"], SAISIE_CSV, widths=[1.5, 2.2, 1.6, 6.2, 2.5, 2.5],
      align_right=(4, 5))
box("Contrôle avant import", ["Débit = crédit par pièce ; compte fournisseur existant ; taux de TVA cohérent avec la nature de l'achat ; "
    "pièce non déjà saisie (P-004 est un doublon de P-001)."])
doc.add_heading("Étape 3 — Prioriser", 3)
table(["Dossier", "Échéance", "Risque", "Volume", "Score", "Rang", "Justification"], PRIORISATION,
      widths=[2.8, 1.6, 1.4, 1.5, 1.3, 1.2, 6.7], font=8.5)
doc.add_heading("Étape 4 — Clôturer", 3)
para("Chaque société entre dans le déroulé de la Partie 1 dans l'ordre de priorité. L'agent Relance client "
     "envoie à chaque gérant la liste des pièces à redemander (P-006, P-009, P-010) et l'agent Suivi des dossiers "
     "met à jour le tableau RAG du cabinet.")

# ===================================================================== 5 Kit
page_break()
doc.add_heading("5. Le Kit Clôture 2026", 1)
doc.add_heading("Les 6 agents IA", 2)
for name, mission, inp, out, guard in AGENTS:
    doc.add_heading(name, 3)
    table(["Rubrique", "Détail"], [("Mission", mission), ("Entrées", inp), ("Sorties", out), ("Garde-fou", guard)], widths=[2.8, 13.7], font=9)
doc.add_heading("Les 10 skills Claude", 2)
table(["Skill", "Déclencheur", "Livrable"], SKILLS, widths=[4.8, 6, 5.7], font=9)
para("**Exemple de fichier SKILL.md** (skill rapprochement-bancaire) :", color=NAVY)
box(None, SKILL_EXEMPLE.split("\n"), fill="F5F6F8", edge="1F2A44", mono=True)
doc.add_heading("Les 50 prompts", 2)
para("Remplacez les éléments entre crochets. Chaque prompt est numéroté (P01 à P50) et référencé dans la check-list Excel.")
k = 1
for cat, plist in PROMPTS:
    doc.add_heading(cat, 3)
    for ptxt in plist:
        p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(4); p.paragraph_format.left_indent = Cm(0.9)
        p.paragraph_format.first_line_indent = Cm(-0.9)
        r = p.add_run(f"P{k:02d}  "); r.bold = True; r.font.color.rgb = ORANGE
        p.add_run(ptxt)
        k += 1
doc.add_heading("La check-list de clôture (Excel)", 2)
para(f"Le fichier Checklist_Cloture_2026.xlsx contient {len(CHECKLIST)} contrôles répartis en 9 phases, avec responsable, "
     "statut (menu déroulant), date et prompt associé. Extrait :")
table(["Phase", "Contrôle", "Prompt"], CHECKLIST[:10], widths=[3.8, 10.7, 2], font=9)

# ===================================================================== 6 Modèles
page_break()
doc.add_heading("6. Modèles de courriers", 1)
para("Les modèles sont rédigés pour être adaptés par l'agent Relance client. Ils sont toujours enregistrés en brouillon.")
for t_, obj, lines in MODELES:
    doc.add_heading(t_, 3)
    box(obj, lines, fill="FAFAFA", edge="1F2A44")

# ===================================================================== 7 Exercices
page_break()
doc.add_heading("7. Dossier d'entraînement", 1)
para("Faites chaque exercice d'abord avec Claude, puis comparez au corrigé. Notez le prompt utilisé et le temps passé.")
for t_, enonce, corrige in EXERCICES:
    doc.add_heading(t_, 2)
    para("**Énoncé**", color=NAVY)
    bullets(enonce)
    box("Corrigé", corrige, fill="EEF7EE", edge="2E7D32")

# ===================================================================== 8 Vidéos
page_break()
doc.add_heading("8. Programme des 30 vidéos (30 min chacune)", 1)
k = 1
rows = []
for bloc, vids in VIDEOS:
    for v in vids:
        rows.append((f"V{k:02d}", bloc.split(" — ")[0], v)); k += 1
table(["N°", "Bloc", "Titre"], rows, widths=[1.3, 2.4, 12.8], font=9)

# ===================================================================== 9 Annexes
doc.add_heading("9. Calendrier fiscal de la clôture 2026", 1)
table(["Échéance", "Obligation"], CALENDRIER, widths=[4.5, 12])
doc.add_heading("Les 5 pièges à éviter", 2)
table(["Piège", "Symptôme", "Parade"], PIEGES, widths=[3.3, 6, 7.2])
doc.add_heading("Suivi en janvier 2027", 2)
bullets(["3 séances de questions-réponses de 1h30 sur les dossiers réels des participants (anonymisés).",
         "Thèmes : 9421 (avant le 1er mars), IS et liasse (avant le 31 mars), retours d'expérience sur le kit."])
doc.add_heading("Modèle d'attestation de participation", 2)
box(None, ["**ATTESTATION DE PARTICIPATION**",
           "Nous attestons que [Prénom NOM], collaborateur(trice) du cabinet [Cabinet], a suivi la formation "
           "« Travaux de fin d'année avec Claude » (3 séances live les 19, 20 et 23 décembre 2026, soit 6h30, "
           "et le parcours de 30 vidéos).",
           "Fait à [ville], le [date].", "[Signature du formateur]"], fill="FFFFFF", edge="E05818")
para("")
box("Avertissement", [DISCLAIMER])

doc.save(OUT)
print("ok", OUT)
