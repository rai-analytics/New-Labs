import zipfile
import xml.etree.ElementTree as ET
import os
import shutil

def extract_docx_text(docx_path):
    try:
        with zipfile.ZipFile(docx_path) as z:
            xml_content = z.read('word/document.xml')
            root = ET.fromstring(xml_content)
            
            text_runs = []
            for paragraph in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
                para_text = []
                for run in paragraph.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'):
                    if run.text:
                        para_text.append(run.text)
                if para_text:
                    text_runs.append(''.join(para_text))
                else:
                    text_runs.append('')
            return '\n'.join(text_runs)
    except Exception as e:
        return f"Error: {e}"

base_dir = r"a:\Data Analytics 2_0\New Labs"

# Define Lab 12 and 13 directories
lab12_dir = os.path.join(base_dir, "Lab_12")
lab12_datasets = os.path.join(lab12_dir, "Datasets")
lab13_dir = os.path.join(base_dir, "Lab_13")
lab13_datasets = os.path.join(lab13_dir, "Datasets")

# Create folders
os.makedirs(lab12_datasets, exist_ok=True)
os.makedirs(lab13_datasets, exist_ok=True)
print("Created directories for Lab_12 and Lab_13.")

# Copy Lab 12 excel file if exists
xlsx_src = os.path.join(base_dir, "Lab12_Organize_Data_Python_Excel.xlsx")
xlsx_dst = os.path.join(lab12_datasets, "Lab12_Organize_Data_Python_Excel.xlsx")
if os.path.exists(xlsx_src):
    shutil.copy2(xlsx_src, xlsx_dst)
    print(f"Copied Excel file to {xlsx_dst}")

# Extract Word docs
targets = [
    ("Lab12_Organize_Data_Python_Excel.docx", os.path.join(lab12_dir, "Lab12_extracted.txt")),
    ("Lab13_Data_Aggregation.docx", os.path.join(lab13_dir, "Lab13_extracted.txt"))
]

for doc_name, txt_path in targets:
    docx_path = os.path.join(base_dir, doc_name)
    if os.path.exists(docx_path):
        text = extract_docx_text(docx_path)
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Extracted {doc_name} -> {txt_path}")
    else:
        print(f"File not found: {docx_path}")
