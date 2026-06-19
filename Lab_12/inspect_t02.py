import openpyxl
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

excel_path = r"a:\Data Analytics 2_0\New Labs\Lab_12\Datasets\Lab12_Organize_Data_Python_Excel.xlsx"
if os.path.exists(excel_path):
    wb = openpyxl.load_workbook(excel_path, read_only=True)
    sheet_name = 'T02 Filter'
    if sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        print(f"\n--- Sheet: {sheet_name} (First 20 rows) ---")
        rows = list(sheet.iter_rows(max_row=20, values_only=True))
        for idx, row in enumerate(rows):
            if any(cell is not None for cell in row):
                non_none_cells = [(col_idx, val) for col_idx, val in enumerate(row) if val is not None]
                print(f"Row {idx+1}: {non_none_cells}")
    else:
        print(f"Sheet not found: {sheet_name}")
else:
    print(f"File not found: {excel_path}")
