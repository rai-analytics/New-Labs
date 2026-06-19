import openpyxl
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

excel_path = r"a:\Data Analytics 2_0\New Labs\Lab_12\Datasets\Lab12_Organize_Data_Python_Excel.xlsx"
if os.path.exists(excel_path):
    wb = openpyxl.load_workbook(excel_path, read_only=True)
    unsolved_sheets = [s for s in wb.sheetnames if 'Unsolved' in s]
    print(f"Checking workbook: {os.path.basename(excel_path)}")
    for sheet_name in unsolved_sheets:
        sheet = wb[sheet_name]
        
        # Count non-empty rows
        non_empty_count = 0
        all_rows = list(sheet.iter_rows(values_only=True))
        for row in all_rows:
            if any(cell is not None for cell in row):
                non_empty_count += 1
                
        print(f"Sheet: {sheet_name} -> Total rows: {len(all_rows)}, Non-empty rows: {non_empty_count}")
        # Print a few non-empty rows from the bottom or middle
        non_empty_rows = [idx for idx, r in enumerate(all_rows) if any(c is not None for c in r)]
        print(f"  First 5 non-empty rows: {non_empty_rows[:5]}")
        print(f"  Last 5 non-empty rows: {non_empty_rows[-5:]}")
else:
    print(f"File not found: {excel_path}")
