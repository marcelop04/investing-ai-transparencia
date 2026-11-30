"""Ejecuta una copia del notebook utilizando un kernel IPython en proceso."""
from pathlib import Path
import os
import sys

import nbformat
from IPython.utils.capture import capture_output
from ipykernel.inprocess.ipkernel import InProcessKernel

root = Path(__file__).resolve().parent
source = root / "Lab13-G5_MLOps_Transparencia_Palacios_Cherre.ipynb"
notebook = nbformat.read(source, as_version=4)
os.chdir(root)
shell = InProcessKernel().shell
shell.enable_matplotlib("inline")
code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
for number, cell in enumerate(code_cells, start=1):
    with capture_output() as out:
        result = shell.run_cell(cell.source, store_history=True)
    if not result.success:
        print(out.stdout, file=sys.stderr)
        print(out.stderr, file=sys.stderr)
        result.raise_error()
    cell.execution_count = number
    cell.outputs = [
        nbformat.v4.new_output("stream", name=name, text=value)
        for name, value in (("stdout", out.stdout), ("stderr", out.stderr)) if value
    ]
    cell.outputs.extend(
        nbformat.v4.new_output("display_data", data=item.data, metadata=item.metadata)
        for item in out.outputs
    )
    print(f"Bloque {number:02} ejecutado", flush=True)
notebook.metadata.language_info.version = sys.version.split()[0]
nbformat.validate(notebook)
nbformat.write(notebook, root / "notebook_verificado.ipynb")
