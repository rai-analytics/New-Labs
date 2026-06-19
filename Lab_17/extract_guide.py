import json
import os

nb_path = r'A:\Data_Analytics_2.0\New Labs\Lab_17\Lab17_Data_Analysis.ipynb'
out_path = r'A:\Data_Analytics_2.0\New Labs\Lab_17\Lab17_Data_Analysis_Guide.md'

with open(nb_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

markdown_out = []
markdown_out.append('# 📖 Lab 17 Socratic Guide: "Types of Data Analysis"\n')
markdown_out.append('**Lab Topic:** Descriptive, Diagnostic, Hypothesis Testing, Predictive, Prescriptive, PCA, Clustering, and Association Analysis\n')
markdown_out.append('**Tooling Environment:** Jupyter Notebook (`Lab17_Data_Analysis.ipynb`) and Google Colab\n\n')
markdown_out.append('This guide lists the exact code blocks and task explanations from your notebook so you can follow along, copy-paste if needed, or study the step-by-step logic.\n\n')

for cell in nb['cells']:
    ctype = cell['cell_type']
    source = "".join(cell['source'])
    
    if ctype == 'markdown':
        # Add spacing and format markdown text nicely
        markdown_out.append(f"{source}\n\n")
    elif ctype == 'code':
        # Skip the code cell if it's empty
        if not source.strip():
            continue
        # Add code block formatting
        markdown_out.append("```python\n")
        markdown_out.append(source)
        if not source.endswith('\n'):
            markdown_out.append('\n')
        markdown_out.append("```\n\n")

with open(out_path, 'w', encoding='utf-8') as f:
    f.writelines(markdown_out)

print("Guide generated successfully at:", out_path)
