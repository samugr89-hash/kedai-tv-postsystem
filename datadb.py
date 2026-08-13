from openpyxl import Workbook, load_workbook

import os

FILE = "data.xlsx"

def simpan_data(nama, phone, jenama, model, masalah):
    if not os.path.exists(FILE):
        wb = Workbook()
        ws = wb.active
        ws.append(["Nama", "Phone", "Jenama", "Model", "Masalah"])
        wb.save(FILE)

    wb = load_workbook(FILE)
    ws = wb.active
    ws.append([nama, phone, jenama, model, masalah])
    wb.save(FILE)