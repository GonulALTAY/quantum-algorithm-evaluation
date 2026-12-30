"""Execute each notebook's Python code cells in sequence, using plain Python.
Does not require Jupyter; not a kernel/UI validation. Prints a concise log.
"""
from pathlib import Path
import json,contextlib,io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
def main():
    total=0
    for p in sorted((ROOT/"notebooks").glob("*.ipynb")):
        data=json.loads(p.read_text());env={"__name__":"__main__"};count=0
        for i,cell in enumerate(data["cells"]):
            if cell["cell_type"]!="code": continue
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile("".join(cell["source"]),f"{p.name}:cell{i}","exec"),env)
            plt.close("all");count+=1
        print(f"PASS {p.name}: {count} Python cells");total+=count
    print(f"PASS {total} Python code cells; optional SDK branch only if installed.")
if __name__=="__main__":main()
