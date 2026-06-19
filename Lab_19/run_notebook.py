import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

notebook_path = r"a:\Data_Analytics_2.0\New Labs\Lab_19\Lab19_Submission.ipynb"
print("Reading notebook...")
with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = nbformat.read(f, as_version=4)

print("Executing all cells in the notebook (this may take a few seconds to process the data)...")
ep = ExecutePreprocessor(timeout=600, kernel_name='python3')
# Execute the notebook inside the Lab_19 folder so it finds the 'Datasets' subdirectory
ep.preprocess(nb, {'metadata': {'path': r'a:\Data_Analytics_2.0\New Labs\Lab_19'}})

print("Saving executed notebook...")
with open(notebook_path, 'w', encoding='utf-8') as f:
    nbformat.write(nb, f)

print("Notebook execution completed successfully and outputs are saved!")
