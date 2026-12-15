import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from content import CHECKLIST, PROMPTS, SOCIETES
wb = Workbook(); ws = wb.active; ws.title = "Check-list clôture"
navy = PatternFill("solid", fgColor="1F2A44"); thin = Side(style="thin", color="D9D9D9")
ws["A1"] = "Check-list de clôture 2026 — Kit Claude"; ws["A1"].font = Font(bold=True, size=14, color="1F2A44")
ws["A2"] = "Dossier :"; ws["B2"] = "[Société]"; ws["D2"] = "Collaborateur :"; ws["E2"] = "[Nom]"
ws["A3"] = "Avancement :"; ws["B3"] = f'=IFERROR(COUNTIF(E6:E{5+len(CHECKLIST)},"Fait")/COUNTA(B6:B{5+len(CHECKLIST)}),0)'
ws["B3"].number_format = "0%"; ws["B3"].font = Font(bold=True, color="E05818", size=12)
hdr = ["N°", "Phase", "Contrôle", "Responsable", "Statut", "Date", "Prompt", "Commentaire / référence"]
for i, h in enumerate(hdr, 1):
    c = ws.cell(row=5, column=i, value=h); c.fill = navy; c.font = Font(bold=True, color="FFFFFF"); c.alignment = Alignment(vertical="center")
for r, (ph, ctrl, pr) in enumerate(CHECKLIST, 6):
    for col, v in enumerate([r - 5, ph, ctrl, "", "À faire", "", pr, ""], 1):
        c = ws.cell(row=r, column=col, value=v); c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
        c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.cell(row=r, column=6).number_format = "DD/MM/YYYY"
dv = DataValidation(type="list", formula1='"À faire,En cours,Bloqué,Fait,N/A"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f"E6:E{5+len(CHECKLIST)}")
rng = f"E6:E{5+len(CHECKLIST)}"
for val, col in (("Fait", "C8E6C9"), ("Bloqué", "FFCDD2"), ("En cours", "FFE0B2")):
    ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{val}"'], fill=PatternFill("solid", fgColor=col)))
for col, w in zip("ABCDEFGH", (5, 22, 58, 16, 12, 12, 9, 40)): ws.column_dimensions[col].width = w
ws.freeze_panes = "A6"; ws.auto_filter.ref = f"A5:H{5+len(CHECKLIST)}"
# Prompts
wp = wb.create_sheet("50 prompts")
for i, h in enumerate(["N°", "Famille", "Prompt"], 1):
    c = wp.cell(row=1, column=i, value=h); c.fill = navy; c.font = Font(bold=True, color="FFFFFF")
k = 1
for cat, pl in PROMPTS:
    for p in pl:
        wp.append([f"P{k:02d}", cat, p]); wp.cell(row=k + 1, column=3).alignment = Alignment(wrap_text=True, vertical="top"); k += 1
for col, w in zip("ABC", (6, 26, 110)): wp.column_dimensions[col].width = w
wp.freeze_panes = "A2"
# Suivi multi-dossiers
wd = wb.create_sheet("Suivi des dossiers")
h2 = ["Dossier", "Activité", "Collaborateur", "Étape en cours", "% avancement", "Blocage", "Prochaine action", "Échéance", "Statut RAG"]
for i, h in enumerate(h2, 1):
    c = wd.cell(row=1, column=i, value=h); c.fill = navy; c.font = Font(bold=True, color="FFFFFF")
for code, name, act, tva, part in SOCIETES:
    wd.append([name, act, "", "Tri des pièces", 0.1, "", "", "31/03/2027", ""])
for r in range(2, 5): wd.cell(row=r, column=5).number_format = "0%"
dv2 = DataValidation(type="list", formula1='"Vert,Orange,Rouge"'); wd.add_data_validation(dv2); dv2.add("I2:I50")
for val, col in (("Vert", "C8E6C9"), ("Rouge", "FFCDD2"), ("Orange", "FFE0B2")):
    wd.conditional_formatting.add("I2:I50", CellIsRule(operator="equal", formula=[f'"{val}"'], fill=PatternFill("solid", fgColor=col)))
for col, w in zip("ABCDEFGHI", (24, 22, 16, 18, 13, 26, 30, 12, 11)): wd.column_dimensions[col].width = w
wb.save(sys.argv[1]); print("ok")
