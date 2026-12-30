"""Static validation of the distributed code; does not execute notebook cells."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
paths = sorted(ROOT.glob("0[1-4]_MAMViT*.ipynb"))
if len(paths) != 4:
    raise SystemExit(f"Expected four notebooks, found {len(paths)}")
code_count = 0
for path in paths:
    data = json.loads(path.read_text(encoding="utf-8"))
    for index, cell in enumerate(data["cells"]):
        source = "".join(cell["source"])
        if re.search(r"/home/[^/]+/Desktop/|[A-Z]:\\\\Users\\\\", source):
            raise ValueError(f"Machine-specific path: {path.name}, cell {index}")
        if cell["cell_type"] == "code":
            if cell.get("outputs") != [] or cell.get("execution_count") is not None:
                raise ValueError(f"Executed cell: {path.name}, cell {index}")
            compile(source, f"{path.name}:cell{index}", "exec")
            code_count += 1
    print(f"PASS: {path.name}")
print(f"PASS: {len(paths)} notebooks, {code_count} code cells, no execution outputs.")
