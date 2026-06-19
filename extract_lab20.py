import docx
import os

docx_path = r"a:\Data_Analytics_2.0\New Labs\EDA_Lab_Data_Analytics.docx"
txt_path = r"a:\Data_Analytics_2.0\New Labs\EDA_Lab_Data_Analytics_extracted.txt"

print(f"Opening {docx_path}...")
doc = docx.Document(docx_path)

out_text = []

# Iterate through document elements in order to preserve paragraph and table sequence
for element in doc.element.body:
    if element.tag.endswith('p'):
        # It's a paragraph
        p = docx.text.paragraph.Paragraph(element, doc)
        out_text.append(p.text)
    elif element.tag.endswith('tbl'):
        # It's a table
        t = docx.table.Table(element, doc)
        out_text.append("\n=== TABLE ===")
        for row in t.rows:
            row_data = [cell.text.strip().replace("\n", " ") for cell in row.cells]
            out_text.append(" | ".join(row_data))
        out_text.append("=============\n")

print(f"Writing extracted text to {txt_path}...")
with open(txt_path, "w", encoding="utf-8") as f:
    f.write("\n".join(out_text))

print("Extraction completed successfully!")
