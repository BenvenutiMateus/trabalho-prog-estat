import nbformat

arquivos = ["Ex1.ipynb", "Ex2.ipynb","Ex3.ipynb","Ex4.ipynb"]
notebook_final = nbformat.v4.new_notebook()

for arq in arquivos:
    nb = nbformat.read(arq, as_version=4)
    notebook_final.cells.extend(nb.cells)

nbformat.write(notebook_final, "Trabalho.ipynb")
