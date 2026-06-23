"""Genera Convocatorias_ODS.xlsx a partir de datos_convocatorias.json"""
import json, os
from datetime import datetime, date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

BASE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE, "datos_convocatorias.json"), encoding="utf-8") as f:
    datos = json.load(f)

def estatus_real(c):
    """Recalcula si una convocatoria con fecha quedó cerrada."""
    fl = c.get("fecha_limite", "")
    try:
        d = datetime.strptime(fl, "%Y-%m-%d").date()
        return "Abierta" if d >= date.today() else "Cerrada (revisar próxima edición)"
    except ValueError:
        return c.get("estatus", "")

# orden: abiertas primero, por fecha límite más próxima
def clave(c):
    try:
        d = datetime.strptime(c.get("fecha_limite",""), "%Y-%m-%d").date()
        return (0 if d >= date.today() else 2, d)
    except ValueError:
        return (1, date.max)
datos.sort(key=clave)

wb = Workbook()
ws = wb.active
ws.title = "Convocatorias"

encabezados = ["Convocatoria","Tipo","Ámbito","ODS alineados","Descripción",
               "Información solicitada / Requisitos","Monto","Fecha límite",
               "Estatus","Liga","Última revisión"]

AZUL = "1F4E5F"; AZULCLARO = "DCE9EE"; VERDE = "2E7D32"; ROJO = "C0392B"; GRIS = "7F8C8D"
borde = Border(*[Side(style="thin", color="D0D0D0")]*4)

# Título
ws.merge_cells("A1:K1")
t = ws["A1"]
t.value = "Convocatorias, Premios y Grants alineados a los ODS — Organizaciones en México"
t.font = Font(name="Arial", bold=True, size=14, color="FFFFFF")
t.fill = PatternFill("solid", start_color=AZUL)
t.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[1].height = 30
ws.merge_cells("A2:K2")
s = ws["A2"]
s.value = "Actualizado: " + datetime.now().strftime("%d/%m/%Y") + "  ·  Fuente: búsqueda semanal automatizada"
s.font = Font(name="Arial", italic=True, size=9, color=GRIS)
s.alignment = Alignment(horizontal="center")

# Encabezados
fila_enc = 3
for col, h in enumerate(encabezados, 1):
    c = ws.cell(row=fila_enc, column=col, value=h)
    c.font = Font(name="Arial", bold=True, size=10, color="FFFFFF")
    c.fill = PatternFill("solid", start_color=AZUL)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c.border = borde
ws.row_dimensions[fila_enc].height = 28

hoy = datetime.now().strftime("%d/%m/%Y")
for i, c in enumerate(datos):
    r = fila_enc + 1 + i
    est = estatus_real(c)
    fila = [c.get("convocatoria",""), c.get("tipo",""), c.get("ambito",""),
            c.get("ods",""), c.get("descripcion",""), c.get("requisitos",""),
            c.get("monto",""), c.get("fecha_limite",""), est, c.get("liga",""), hoy]
    for col, val in enumerate(fila, 1):
        cell = ws.cell(row=r, column=col, value=val)
        cell.font = Font(name="Arial", size=9)
        cell.alignment = Alignment(vertical="top", wrap_text=True)
        cell.border = borde
        if col == 10 and val:  # Liga como hipervínculo
            cell.hyperlink = val
            cell.font = Font(name="Arial", size=9, color="1155CC", underline="single")
    # color del estatus
    ecell = ws.cell(row=r, column=9)
    if est.startswith("Abierta"):
        ecell.font = Font(name="Arial", size=9, bold=True, color=VERDE)
    elif est.startswith("Cerrada"):
        ecell.font = Font(name="Arial", size=9, bold=True, color=ROJO)
    else:
        ecell.font = Font(name="Arial", size=9, bold=True, color=GRIS)
    if i % 2 == 1:
        for col in range(1, 12):
            ws.cell(row=r, column=col).fill = PatternFill("solid", start_color=AZULCLARO)

anchos = [26,16,20,26,46,46,22,14,22,30,13]
for col, w in enumerate(anchos, 1):
    ws.column_dimensions[get_column_letter(col)].width = w

ws.freeze_panes = "A4"
ws.auto_filter.ref = f"A{fila_enc}:K{fila_enc+len(datos)}"

out = os.path.join(BASE, "Convocatorias_ODS.xlsx")
wb.save(out)
print("Excel generado:", out, "con", len(datos), "convocatorias")
