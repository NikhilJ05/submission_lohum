"""Script to execute Jupyter notebooks and display results."""
import json
import sys
from pathlib import Path

def run_notebook(notebook_path: Path):
    """Execute all code cells in a notebook."""
    print(f"\n{'='*70}")
    print(f"Running: {notebook_path.name}")
    print(f"{'='*70}\n")
    
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    code_cells = [cell for cell in nb['cells'] if cell['cell_type'] == 'code']
    
    for i, cell in enumerate(code_cells, 1):
        source = ''.join(cell['source'])
        if source.strip():
            print(f"\n--- Cell {i} ---")
            try:
                exec(source, globals())
            except Exception as e:
                print(f"Error in cell {i}: {e}")
                # Continue with next cell
                continue
    
    print(f"\n{'='*70}")
    print(f"Completed: {notebook_path.name}")
    print(f"{'='*70}\n")

if __name__ == "__main__":
    # Set UTF-8 encoding for output
    if sys.platform == 'win32':
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    
    notebooks = [
        Path("01_data_processing.ipynb"),
        Path("02_analysis_and_modeling.ipynb"),
    ]
    
    for nb_path in notebooks:
        if nb_path.exists():
            run_notebook(nb_path)
        else:
            print(f"Warning: {nb_path} not found!")

