from openpyxl import Workbook
from openpyxl.utils import get_column_letter


def export_to_excel(leads, filename):
    wb = Workbook()

    ws = wb.active

    ws.title = "Leads"

    ws.append([
        "Business Name",
        "Email",
        "Phone Number",
        "Website",
        "Location"
    ])

    for lead in leads:

        ws.append([
            lead.name,
            lead.email,
            lead.phone,
            lead.website,
            lead.location
        ])

    for column_cells in ws.columns:
        length = max(len(str(cell.value)) if cell.value else 0 for cell in column_cells)
        ws.column_dimensions[get_column_letter(column_cells[0].column)].width = min(length + 3, 50)

    wb.save(filename)