import sys
import io
import subprocess
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    # 1. Run Lab_3.py and capture the output
    result = subprocess.run(['python', 'Lab_3.py'], capture_output=True, text=True)
    output_text = result.stdout

    # 2. Read the source code
    with open('Lab_3.py', 'r', encoding='utf-8') as f:
        code_text = f.read()

    # 3. Read the answers
    with open('Lab_3_Answers.md', 'r', encoding='utf-8') as f:
        answers_text = f.read()

    # 4. Create the Word Document
    doc = docx.Document()
    
    # Title
    title = doc.add_heading('Lab 3: Basic Data Structures - Submission', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Code Section
    doc.add_heading('1. Python Code', level=1)
    doc.add_paragraph('Below is the complete Python code for Tasks 1 through 6, including the challenge.')
    p_code = doc.add_paragraph(code_text)
    p_code.style = 'No Spacing'
    for run in p_code.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)

    doc.add_page_break()

    # Output Section
    doc.add_heading('2. Execution Output', level=1)
    doc.add_paragraph('Below is the console output from running the code above.')
    p_out = doc.add_paragraph(output_text)
    p_out.style = 'No Spacing'
    for run in p_out.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)

    doc.add_page_break()

    # Answers Section
    doc.add_heading('3. Reflection & Questions', level=1)
    doc.add_paragraph(answers_text)

    # Save
    doc.save('Lab_3_Final_Submission.docx')
    print("Word document created successfully.")

if __name__ == '__main__':
    main()
