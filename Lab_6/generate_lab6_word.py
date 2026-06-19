import subprocess
import docx
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    # 1. Run Lab_6.py and capture the output
    result = subprocess.run(['python', 'Lab_6.py'], capture_output=True, text=True)
    output_text = result.stdout

    # 2. Read the source code
    with open('Lab_6.py', 'r', encoding='utf-8') as f:
        code_text = f.read()

    # 3. Read the answers/summaries
    with open('Lab_6_Answers.md', 'r', encoding='utf-8') as f:
        answers_text = f.read()

    # 4. Create the Word Document
    doc = docx.Document()
    
    title = doc.add_heading('Lab 6: Data Analytics ETL (Tasks 8-15) - Submission', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Code Section
    doc.add_heading('1. Python Code', level=1)
    doc.add_paragraph('Below is the Python code for Tasks 8 through 15.')
    p_code = doc.add_paragraph(code_text)
    p_code.style = 'No Spacing'
    for run in p_code.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)

    doc.add_page_break()

    # Output Section
    doc.add_heading('2. Execution Output', level=1)
    doc.add_paragraph('Below is the console output from running the code.')
    p_out = doc.add_paragraph(output_text)
    p_out.style = 'No Spacing'
    for run in p_out.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)

    doc.add_page_break()

    # Answers Section
    doc.add_heading('3. Logic Summaries', level=1)
    doc.add_paragraph(answers_text)

    # Save
    doc.save('Lab_6_Final_Submission.docx')
    print("Word document created successfully.")

if __name__ == '__main__':
    main()
