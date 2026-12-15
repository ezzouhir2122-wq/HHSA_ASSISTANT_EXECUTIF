# -*- coding: utf-8 -*-
import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from content import *

NAVY = RGBColor(0x1F, 0x2A, 0x44); ORANGE = RGBColor(0xE0, 0x58, 0x18)
GREY = RGBColor(0x55, 0x5B, 0x66); LIGHT = RGBColor(0xF5, 0xF6, 0xF8); WHITE = RGBColor(255, 255, 255)
PEACH = RGBColor(0xFF, 0xF4, 0xEC); BLUEGREY = RGBColor(0xEE, 0xF1, 0xF6)
FONT = "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W, H = 13.333, 7.5
num = [0]


def rect(s, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb = fill
    if line: r.line.color.rgb = line
    else: r.line.fill.background()
    r.shadow.inherit = False
    return r


def text(s, x, y, w, h, t, size=16, color=NAVY, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, italic=False):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03)
    lines = t if isinstance(t, list) else [t]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        add_rich(p, ln, size, color, bold, italic)
    return tb


def add_rich(p, ln, size, color, bold=False, italic=False):
    parts = ln.split("**")
    for j, part in enumerate(parts):
        if not part: continue
        r = p.add_run(); r.text = part
        f = r.font; f.name = FONT; f.size = Pt(size); f.color.rgb = color; f.bold = bold or j % 2 == 1; f.italic = italic


def bullets(s, x, y, w, h, items, size=16, color=NAVY, gap=6, marker="▪"):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        r = p.add_run(); r.text = marker + "  "; r.font.color.rgb = ORANGE; r.font.size = Pt(size); r.font.name = FONT; r.font.bold = True
        add_rich(p, it, size, color)
    return tb


def notes(s, t):
    s.notes_slide.notes_text_frame.text = t


def slide(title, kicker=None, note=None):
    s = prs.slides.add_slide(BLANK)
    num[0] += 1
    rect(s, 0, 0, 0.18, H, ORANGE)
    if kicker:
        text(s, 0.6, 0.35, 10, 0.35, kicker.upper(), 12, ORANGE, True)
    text(s, 0.6, 0.62 if kicker else 0.45, 12.1, 0.8, title, 28, NAVY, True)
    text(s, 0.6, 7.0, 9, 0.3, f"{TITLE}  ·  Kit Clôture 2026", 9, GREY)
    text(s, 12.0, 7.0, 0.8, 0.3, str(num[0]), 9, GREY, align=PP_ALIGN.RIGHT)
    if note: notes(s, note)
    return s


def section(kicker, title, sub, note=None):
    s = prs.slides.add_slide(BLANK); num[0] += 1
    rect(s, 0, 0, W, H, NAVY)
    rect(s, 0.8, 2.45, 1.2, 0.08, ORANGE)
    text(s, 0.8, 1.8, 11, 0.5, kicker.upper(), 16, ORANGE, True)
    text(s, 0.8, 2.75, 11.5, 1.6, title, 40, WHITE, True)
    text(s, 0.8, 4.4, 11.5, 1.2, sub, 18, RGBColor(0xC9, 0xCF, 0xDB))
    if note: notes(s, note)
    return s


def table(s, x, y, w, header, rows, colw, size=12, rowh=0.36, total=(), right=()):
    shp = s.shapes.add_table(len(rows) + 1, len(header), Inches(x), Inches(y), Inches(w), Inches(rowh * (len(rows) + 1)))
    t = shp.table
    tot = sum(colw)
    for i, cw in enumerate(colw):
        t.columns[i].width = Emu(int(Inches(w) * cw / tot))
    for r in range(len(rows) + 1):
        t.rows[r].height = Inches(rowh)
        for c in range(len(header)):
            cell = t.cell(r, c)
            val = header[c] if r == 0 else str(rows[r - 1][c])
            cell.margin_left = cell.margin_right = Inches(0.08); cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]; p.text = ""
            if c in right and r > 0: p.alignment = PP_ALIGN.RIGHT
            run = p.add_run(); run.text = val; f = run.font; f.name = FONT; f.size = Pt(size)
            cell.fill.solid()
            if r == 0:
                cell.fill.fore_color.rgb = NAVY; f.color.rgb = WHITE; f.bold = True
            elif (r - 1) in total:
                cell.fill.fore_color.rgb = RGBColor(0xFB, 0xE3, 0xD6); f.color.rgb = NAVY; f.bold = True
            else:
                cell.fill.fore_color.rgb = LIGHT if r % 2 == 0 else WHITE; f.color.rgb = NAVY
    return t


def card(s, x, y, w, h, title, body, fill=PEACH, edge=ORANGE, tsize=15, bsize=13):
    rect(s, x, y, w, h, fill)
    rect(s, x, y, 0.07, h, edge)
    text(s, x + 0.2, y + 0.12, w - 0.3, 0.45, title, tsize, edge if edge != NAVY else NAVY, True)
    if isinstance(body, list):
        bullets(s, x + 0.2, y + 0.58, w - 0.35, h - 0.65, body, bsize, NAVY, 3, "•")
    else:
        text(s, x + 0.2, y + 0.58, w - 0.35, h - 0.65, body, bsize, NAVY)


def prompt(s, x, y, w, h, t, size=13):
    rect(s, x, y, w, h, BLUEGREY); rect(s, x, y, 0.07, h, NAVY)
    text(s, x + 0.2, y + 0.1, 3, 0.3, "PROMPT", 11, NAVY, True)
    text(s, x + 0.2, y + 0.4, w - 0.35, h - 0.45, t, size, NAVY, italic=True)


def fmt(n):
    s_ = f"{abs(n):,.0f}".replace(",", " ")
    return ("− " if n < 0 else "") + s_


# ================================================================== 1 Titre
s = prs.slides.add_slide(BLANK); num[0] += 1
rect(s, 0, 0, W, H, NAVY)
rect(s, 8.9, 0, 4.433, H, ORANGE)
text(s, 0.8, 1.1, 8, 0.4, "FORMATION · CLÔTURE 2026", 16, ORANGE, True)
text(s, 0.8, 1.7, 7.9, 2.2, TITLE, 46, WHITE, True)
text(s, 0.8, 3.95, 7.8, 1.0, SUBTITLE, 22, RGBColor(0xC9, 0xCF, 0xDB))
text(s, 0.8, 5.3, 7.8, 0.4, PUBLIC, 15, WHITE, True)
text(s, 0.8, 5.75, 7.8, 0.4, "Format CGNC · Maroc · exercice clos le 31/12/2026", 14, RGBColor(0xC9, 0xCF, 0xDB))
for i, (a, b) in enumerate([("3", "séances live"), ("30", "vidéos de 30 min"), ("6", "agents IA"), ("50", "prompts")]):
    text(s, 9.4, 1.0 + i * 1.45, 3.6, 0.8, a, 48, WHITE, True)
    text(s, 9.4, 1.75 + i * 1.45, 3.6, 0.4, b, 16, WHITE)
notes(s, "Accueil. Présenter le formateur, le déroulé et la promesse : clôturer plus vite sans perdre la maîtrise.")

# ================================================================== 2 Pourquoi
s = slide("La clôture, c'est la moitié de l'année en trois mois", "Le constat",
          "Faire réagir la salle : combien de dossiers chacun porte, combien de pièces manquantes au 15 décembre.")
items = [("Pièces en vrac", "Photos WhatsApp, PDF, relevés manquants : 30 % du temps passe à chercher et trier."),
         ("Échéances serrées", "9421 avant le 1er mars, IS et liasse avant le 31 mars, TVA chaque mois."),
         ("Contrôles répétitifs", "Rapprochements, lettrages, tableaux de passage : du calcul, pas du jugement."),
         ("Risque", "Une erreur sur la TVA ou l'IS coûte des pénalités au client et la confiance au cabinet.")]
for i, (a, b) in enumerate(items):
    x = 0.6 + (i % 2) * 6.15; y = 1.75 + (i // 2) * 2.35
    card(s, x, y, 5.95, 2.1, a, b, tsize=18, bsize=15)
text(s, 0.6, 6.45, 12, 0.4, "**Claude prépare. Le collaborateur juge et valide.**", 17, ORANGE)

# ================================================================== 3 Objectifs
s = slide("À la fin de la formation, vous saurez…", "Objectifs pédagogiques")
bullets(s, 0.6, 1.7, 12.1, 5.2, OBJECTIFS, 17, NAVY, 9)

# ================================================================== 4 Programme
s = slide("3 séances live, 6h30 de pratique", "Programme")
for i, (sx, jour, h, theme, agenda) in enumerate(SESSIONS):
    x = 0.6 + i * 4.1
    rect(s, x, 1.7, 3.9, 1.15, NAVY)
    text(s, x + 0.2, 1.78, 3.6, 0.4, sx.upper(), 13, ORANGE, True)
    text(s, x + 0.2, 2.15, 3.6, 0.65, f"{jour}\n{h}", 14, WHITE, True)
    rect(s, x, 2.85, 3.9, 3.85, LIGHT)
    text(s, x + 0.2, 2.95, 3.55, 0.8, theme, 12.5, ORANGE, True)
    bullets(s, x + 0.2, 3.8, 3.6, 2.9, [f"**{a}** {b}" for a, b in agenda], 11.5, NAVY, 3, "•")
notes(s, "+ 30 vidéos de 30 min (accès 48 mois) et 3 séances de suivi en janvier.")

# ================================================================== 5 Règles d'or
s = slide("Les 5 règles d'or de Claude en cabinet", "Avant de commencer",
          "Insister sur la loi 09-08 et le secret professionnel. Anonymiser par défaut.")
for i, (a, b) in enumerate(REGLES_OR):
    y = 1.6 + i * 1.04
    rect(s, 0.6, y, 0.75, 0.85, ORANGE, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, 0.6, y, 0.75, 0.85, str(i + 1), 26, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    text(s, 1.55, y - 0.02, 3.3, 0.85, a, 16, NAVY, True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 4.9, y - 0.02, 7.9, 0.9, b, 12, GREY, anchor=MSO_ANCHOR.MIDDLE)

# ================================================================== 6 Projet Claude
s = slide("Un Projet Claude par dossier client", "La méthode")
table(s, 0.6, 1.7, 6.6, ["Élément", "Contenu"], [
    ("Nom", "CLOT2026 — Société A (anonymisé)"),
    ("Fichiers", "Balances N/N-1, grand livre, relevés, paie, TVA, note N-1"),
    ("Conversations", "Une par cycle : trésorerie, inventaire, paie, TVA, IS, liasse"),
], [1.6, 5], 13, 0.6)
rect(s, 7.6, 1.7, 5.2, 4.9, NAVY)
text(s, 7.85, 1.85, 4.8, 0.4, "INSTRUCTIONS DU PROJET", 12, ORANGE, True)
text(s, 7.85, 2.3, 4.75, 4.2,
     ["Tu es collaborateur senior d'un cabinet d'expertise comptable marocain.",
      "Plan comptable CGNC, CGI en vigueur, montants en DH.",
      "Si une donnée manque, écris MANQUANT : n'invente jamais un chiffre.",
      "Cite le compte CGNC et l'article du CGI.",
      "Termine chaque réponse chiffrée par un contrôle des totaux."], 14, WHITE)
card(s, 0.6, 4.35, 6.6, 2.25, "Le prompt de révision en 6 blocs",
     "Rôle · Contexte · Données · Tâche · Format · Contrôle\n« L'écart final doit être 0,00 DH ; sinon liste les opérations suspectes. »",
     bsize=14)

# ================================================================== Partie 1
section("Partie 1", "Clôturer un dossier de A à Z", "Format CGNC — un cas fil rouge chiffré de bout en bout : de l'organisation au tableau de bord.")

s = slide("Le cas fil rouge : Atlas Négoce SARL", "Partie 1", "Cas fictif. Tous les montants se retrouvent d'un module à l'autre.")
table(s, 0.6, 1.65, 7.4, ["Élément", "Donnée"], CAS_FICHE, [2.2, 5.2], 12.5, 0.52)
for i, (m, t_) in enumerate([("M1", "Organisation"), ("M2", "Trésorerie et tiers"), ("M3", "Écritures d'inventaire"),
                             ("M4", "Paie et état 9421"), ("M5", "TVA"), ("M6", "IS"), ("M7", "Liasse, bilan, CPC"), ("M8", "Tableau de bord")]):
    y = 1.65 + i * 0.6
    rect(s, 8.5, y, 0.8, 0.5, ORANGE if i % 2 == 0 else NAVY)
    text(s, 8.5, y, 0.8, 0.5, m, 14, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    text(s, 9.45, y, 3.5, 0.5, t_, 15, NAVY, True, anchor=MSO_ANCHOR.MIDDLE)

# M1
s = slide("M1 — Ce qui manque, ce qui bloque, en 10 minutes", "Organisation du dossier",
          "Démo live : charger la liste des pièces reçues et la check-list. Montrer la classification.")
prompt(s, 0.6, 1.6, 12.1, 1.05, "Voici la liste des pièces reçues pour Atlas Négoce (exercice 2026) et notre check-list de clôture. "
       "Classe les pièces manquantes en Bloquant / Important / Confort et indique l'impact de chacune. Format tableau.")
table(s, 0.6, 2.9, 12.1, ["Priorité", "Pièce manquante", "Impact"], PIECES_MANQUANTES, [1.6, 6, 4.5], 12.5, 0.45)
text(s, 0.6, 6.5, 12, 0.4, "**Gain constaté** : 10 minutes au lieu de 45 — la liste part directement à l'agent Relance client.", 14, ORANGE)

# M2
s = slide("M2 — Rapprochement bancaire au 31/12 : écart nul", "Trésorerie et tiers",
          "Faire vérifier l'égalité des soldes rectifiés : c'est le contrôle qui valide la sortie de Claude.")
R = RAPPRO
rows = [("Solde relevé", fmt(R["banque"]), "Solde 5141", fmt(R["compta"]))]
for b, c in zip(R["banque_items"], R["compta_items"]):
    rows.append((b[0], fmt(b[1]), c[0], fmt(c[1])))
sb = R["banque"] + sum(v for _, v in R["banque_items"])
rows.append(("Solde rectifié", fmt(sb), "Solde rectifié", fmt(sb)))
table(s, 0.6, 1.65, 12.1, ["Côté banque", "DH", "Côté comptabilité", "DH"], rows, [4.4, 1.5, 4.7, 1.5], 12.5, 0.55,
      total=(len(rows) - 1,), right=(1, 3))
card(s, 0.6, 5.1, 12.1, 1.6, "Écritures proposées (à valider)",
     ["D 6147 / C 5141 : 1 180 (frais)   •   D 6134 / C 5141 : 4 940 (assurance)   •   D 5141 / C 3421 : 2 500 (virement Sotelec)"],
     bsize=14)

s = slide("M2 — Clients, fournisseurs, caisse, associés", "Trésorerie et tiers")
for i, (a, b, p_) in enumerate([
    ("Lettrage 3421 / 4411", "Factures > 90 jours, règlements non affectés, écarts de centimes.", "P07"),
    ("Caisse 5161", "Aucun solde créditeur. Espèces > 5 000 DH / jour / fournisseur : déductibilité (art. 11 CGI).", "P09"),
    ("Circularisation", "Lettres pour les 5 premiers clients et fournisseurs, retours rapprochés.", "P08"),
    ("Comptes courants d'associés", "Solde, intérêts comptabilisés, taux maximum déductible.", "P10")]):
    x = 0.6 + (i % 2) * 6.15; y = 1.7 + (i // 2) * 2.5
    card(s, x, y, 5.95, 2.25, a, b + f"\n\nPrompt {p_}", fill=LIGHT, edge=NAVY, tsize=18, bsize=14)

# M3
s = slide("M3 — Le journal d'inventaire, justifié ligne à ligne", "Écritures d'inventaire",
          "Chaque ligne est marquée « À VALIDER ». Insister sur le plafond véhicules et la déductibilité des provisions.")
table(s, 0.6, 1.55, 12.1, ["N°", "Opération", "Calcul", "D", "C", "Montant"],
      [(a, b, c, d, e, fmt(f)) for a, b, c, d, e, f in INVENTAIRE], [0.5, 6.2, 2.2, 0.75, 0.75, 1.3], 11, 0.44, right=(5,))
text(s, 0.6, 6.45, 12.1, 0.45, "**Vigilance** : voiture > 300 000 DH TTC → 30 000 DH à réintégrer · provision déductible si recours judiciaire engagé.", 13, ORANGE)

# M4
s = slide("M4 — Paie et 9421 : l'IR doit se boucler", "Paie et état 9421",
          "Le 9421 se dépose avant le 1er mars. L'écart classique vient du décalage de versement de l'IR de décembre.")
table(s, 0.6, 1.65, 6.2, ["Rapprochement de l'IR", "DH"], [(a, fmt(b)) for a, b in PAIE_9421], [4.8, 1.4], 12.5, 0.62,
      total=(3,), right=(1,))
table(s, 7.1, 1.65, 5.6, ["Contrôle", "Conclusion"], [(a, c) for a, _, c in PAIE_CONTROLES], [2.9, 2.7], 11.5, 0.62)
card(s, 0.6, 5.1, 6.2, 1.55, "Décision du collaborateur",
     "Écart 2 500 DH = AMO de décembre : D 6174 / C 4441. Total IR du 9421 : 186 400 DH.", bsize=13)

# M5
s = slide("M5 — TVA : rapprocher à l'encaissement", "TVA",
          "Régime de droit commun au Maroc : encaissement. Intégrer la variation des créances clients.")
table(s, 0.6, 1.6, 7.2, ["Étape", "DH"], TVA_RAPPRO, [5.2, 2], 12.5, 0.5, total=(len(TVA_RAPPRO) - 1,), right=(1,))
card(s, 8.1, 1.6, 4.6, 2.6, "3 pistes proposées par Claude",
     ["Encaissement de 72 000 TTC fin décembre non déclaré", "Vente exonérée ou à un autre taux", "Erreur de saisie dans une déclaration"],
     bsize=13)
card(s, 8.1, 4.4, 4.6, 2.2, "TVA récupérable : à exclure",
     ["Facture sans ICE du fournisseur", "Facture non payée", "Véhicule de tourisme"], fill=LIGHT, edge=NAVY, bsize=13)

# M6
s = slide("M6 — Du résultat comptable au résultat fiscal", "Impôt sur les sociétés",
          "Demander à Claude l'article du CGI pour chaque ligne. Taux et seuils à vérifier sur la LF en vigueur.")
table(s, 0.6, 1.6, 12.1, ["Retraitement", "Calcul / compte", "DH"], [(a, b, fmt(c)) for a, b, c in IS_PASSAGE],
      [7.5, 2.8, 1.8], 13, 0.6, total=(0, len(IS_PASSAGE) - 1), right=(2,))
text(s, 0.6, 6.0, 12, 0.6, "Taux IS 2026 : 20 % (bénéfice < 100 MDH) · cotisation minimale 0,25 % · déclaration avant le 31/03/2027", 14, ORANGE, True)

s = slide("M6 — IS, cotisation minimale, acomptes", "Impôt sur les sociétés")
table(s, 0.6, 1.6, 8.2, ["Calcul", "DH"], IS_CALCUL, [6.4, 1.8], 12.5, 0.52, total=(3, 5), right=(1,))
for i, (a, b) in enumerate([("176 000", "IS dû 2026"), ("26 000", "reliquat au 31/03/2027"), ("44 000", "par acompte en 2027")]):
    y = 1.6 + i * 1.65
    rect(s, 9.2, y, 3.5, 1.45, NAVY if i != 1 else ORANGE)
    text(s, 9.35, y + 0.1, 3.2, 0.7, a, 32, WHITE, True)
    text(s, 9.35, y + 0.85, 3.2, 0.5, b, 14, WHITE)

# M7
s = slide("M7 — CPC au format CGNC", "Liasse, bilan et CPC")
table(s, 0.6, 1.5, 7.6, ["Compte de produits et charges (simplifié)", "DH"], [(a, fmt(b)) for a, b, _ in CPC], [6, 1.6], 11, 0.36,
      total=tuple(i for i, (_, _, l) in enumerate(CPC) if l == 1), right=(1,))
card(s, 8.5, 1.5, 4.2, 5.2, "8 contrôles de cohérence", [c.split(" (")[0] for c in CONTROLES_LIASSE], fill=LIGHT, edge=NAVY, bsize=11.5)

# M8
s = slide("M8 — Le tableau de bord client en une page", "Tableau de bord")
for i, (a, b, c) in enumerate(KPIS):
    x = 0.6 + (i % 3) * 4.1; y = 1.65 + (i // 3) * 2.05
    rect(s, x, y, 3.9, 1.85, LIGHT); rect(s, x, y, 3.9, 0.07, ORANGE)
    text(s, x + 0.2, y + 0.18, 3.5, 0.4, a, 13, GREY, True)
    text(s, x + 0.2, y + 0.55, 3.5, 0.7, b, 30, NAVY, True)
    text(s, x + 0.2, y + 1.3, 3.5, 0.4, c, 12, GREY)
card(s, 0.6, 5.85, 12.1, 0.95, "Recommandation au gérant",
     "Clients à 57 jours, proche du plafond légal de 60 : relance systématique à J+45 et acompte de 30 % pour les nouveaux clients.", bsize=13)

# ================================================================== Partie 2
section("Partie 2", "Pièces en vrac de plusieurs sociétés", "63 pièces, 3 sociétés, un seul dossier partagé. Trier, saisir, prioriser, clôturer — en une matinée.")

s = slide("Le cas : un gérant, trois sociétés, 63 pièces", "Partie 2")
table(s, 0.6, 1.65, 12.1, ["Code", "Société", "Activité", "TVA", "Particularité"], SOCIETES, [0.8, 3, 2.8, 2.2, 3.3], 14, 0.6)
card(s, 0.6, 4.4, 12.1, 2.2, "La consigne de départ",
     ["Ne jamais deviner une société : sans ICE ou raison sociale lisible, la pièce va en « ? ».",
      "Écarter avant de saisir : doublons, pièces hors exercice, dépenses personnelles.",
      "Chaque pièce reçoit un identifiant unique (P-001 à P-063) pour la traçabilité."], bsize=14)

s = slide("La méthode T-S-P-C", "Partie 2")
for i, (a, b) in enumerate(METHODE_TSPC):
    x = 0.6 + i * 3.08
    rect(s, x, 1.7, 2.9, 1.0, ORANGE if i % 2 == 0 else NAVY)
    text(s, x, 1.7, 2.9, 1.0, a, 20, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    rect(s, x, 2.7, 2.9, 3.9, LIGHT)
    text(s, x + 0.15, 2.85, 2.6, 3.7, b, 14, NAVY)

s = slide("Trier : le tableau produit par Claude", "Étape 1", "Faire chercher les anomalies à la salle avant de montrer la dernière colonne.")
table(s, 0.6, 1.5, 12.1, ["Pièce", "Soc.", "Nature", "Tiers", "Date", "TTC", "Anomalie / statut"],
      [(a, b, c, d, e, f, h) for a, b, c, d, e, f, g, h in TRI], [0.8, 0.5, 1.5, 1.8, 1.2, 1.0, 3.6], 11.5, 0.44, right=(5,))

s = slide("Saisir, puis prioriser", "Étapes 2 et 3")
text(s, 0.6, 1.5, 6, 0.4, "Fichier d'import (CSV) — pièce P-001", 15, NAVY, True)
table(s, 0.6, 1.95, 12.1, ["Journal", "Date", "Compte", "Libellé", "Débit", "Crédit"], SAISIE_CSV, [1, 1.4, 1, 4.6, 1.5, 1.5], 12.5, 0.42,
      right=(4, 5))
text(s, 0.6, 3.85, 6, 0.4, "Matrice de priorité : échéance + risque + volume", 15, NAVY, True)
table(s, 0.6, 4.3, 12.1, ["Dossier", "Éch.", "Risque", "Vol.", "Score", "Rang", "Justification"], PRIORISATION,
      [2, 0.7, 0.8, 0.7, 0.8, 0.7, 6.4], 12, 0.55)

# ================================================================== Kit
section("Le Kit Clôture 2026", "6 agents · 10 skills · 50 prompts", "Check-list Excel, modèles Word, dossier d'entraînement avec corrigés.")

s = slide("Les 6 agents IA du kit", "Kit Clôture 2026", "Chaque agent a un garde-fou explicite : il propose, il ne décide pas.")
for i, (name, mission, inp, out, guard) in enumerate(AGENTS):
    x = 0.6 + (i % 3) * 4.1; y = 1.55 + (i // 3) * 2.7
    rect(s, x, y, 3.9, 2.5, LIGHT); rect(s, x, y, 3.9, 0.07, ORANGE)
    text(s, x + 0.2, y + 0.15, 3.5, 0.45, name, 16, NAVY, True)
    text(s, x + 0.2, y + 0.6, 3.5, 1.15, mission, 12, NAVY)
    text(s, x + 0.2, y + 1.7, 3.5, 0.75, "Garde-fou : " + guard, 10.5, ORANGE, italic=True)

s = slide("Les 10 skills Claude", "Kit Clôture 2026")
table(s, 0.6, 1.5, 12.1, ["Skill", "Déclencheur", "Livrable"], SKILLS, [3.3, 4.6, 4.2], 12.5, 0.46)

s = slide("50 prompts prêts à l'emploi — un échantillon", "Kit Clôture 2026")
picks = [(1, 0), (2, 0), (4, 0), (5, 0), (8, 2)]
k = 0
for j, (ci, pi) in enumerate(picks):
    cat, pl = PROMPTS[ci]
    n_ = sum(len(PROMPTS[x][1]) for x in range(ci)) + pi + 1
    y = 1.45 + j * 1.02
    rect(s, 0.6, y, 1.1, 0.9, ORANGE if j % 2 == 0 else NAVY)
    text(s, 0.6, y, 1.1, 0.9, f"P{n_:02d}", 18, WHITE, True, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    text(s, 1.85, y, 2.6, 0.9, cat, 13, NAVY, True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 4.5, y, 8.2, 0.95, pl[pi], 11.5, GREY, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 6.68, 12, 0.3, "10 familles × 5 prompts : organisation, trésorerie, inventaire, paie, TVA, IS, liasse, tableau de bord, pièces en vrac, cabinet.", 11, GREY)

s = slide("Ce que vous emportez", "Kit Clôture 2026")
for i, (a, b) in enumerate([
    ("Check-list Excel", f"{len(CHECKLIST)} contrôles en 9 phases, statut, responsable, prompt associé."),
    ("6 modèles Word", "Demande de pièces, 2 relances, circularisation, lettre d'affirmation, envoi des comptes."),
    ("Dossier d'entraînement", "5 exercices corrigés : banque, inventaire, 9421, IS, pièces en vrac."),
    ("30 vidéos", "4 blocs : fondamentaux, dossier de A à Z, pièces en vrac, kit au cabinet."),
    ("Suivi en janvier", "3 séances de questions-réponses sur vos dossiers réels."),
    ("Attestation", "Attestation de participation remise à l'issue de la formation.")]):
    x = 0.6 + (i % 3) * 4.1; y = 1.6 + (i // 3) * 2.6
    card(s, x, y, 3.9, 2.35, a, b, fill=PEACH if i % 2 == 0 else LIGHT, edge=ORANGE if i % 2 == 0 else NAVY, tsize=17, bsize=13)

# ================================================================== Fin
s = slide("Calendrier fiscal de la clôture 2026", "Repères")
table(s, 0.6, 1.6, 12.1, ["Échéance", "Obligation"], CALENDRIER, [3.5, 8.6], 14, 0.75)
text(s, 0.6, 6.2, 12, 0.5, "À vérifier sur la Loi de Finances en vigueur et le calendrier DGI.", 12, GREY, italic=True)

s = slide("Les 5 pièges à éviter", "Garde-fous")
table(s, 0.6, 1.6, 12.1, ["Piège", "Symptôme", "Parade"], PIEGES, [2.5, 4.4, 5.2], 14, 0.78)

s = slide("Dossier d'entraînement : à vous de jouer", "Exercices")
for i, (t_, en, co) in enumerate(EXERCICES):
    y = 1.55 + i * 1.03
    rect(s, 0.6, y, 12.1, 0.88, LIGHT if i % 2 == 0 else WHITE)
    rect(s, 0.6, y, 0.07, 0.88, ORANGE)
    text(s, 0.85, y, 4.5, 0.88, t_, 15, NAVY, True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 5.4, y, 7.2, 0.88, en[0], 11.5, GREY, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Corrigés dans le guide Word/PDF, section 7.")

s = prs.slides.add_slide(BLANK); num[0] += 1
rect(s, 0, 0, W, H, NAVY)
text(s, 0.8, 2.0, 11.7, 1.2, "Merci — place aux questions", 44, WHITE, True)
rect(s, 0.8, 3.3, 1.2, 0.08, ORANGE)
text(s, 0.8, 3.6, 11.7, 1.6, ["Rendez-vous en janvier pour les 3 séances de suivi.",
                              "Votre première action demain : créer le Projet Claude de votre dossier le plus urgent."], 20, RGBColor(0xC9, 0xCF, 0xDB))
text(s, 0.8, 6.3, 11.7, 0.5, "HHSA Agency — Workflows agentiques pour cabinets et PME", 13, ORANGE)

prs.save(sys.argv[1])
print("slides:", num[0])
