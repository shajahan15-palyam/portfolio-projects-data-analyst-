from pathlib import Path
import shutil
from run_analysis import load, run

root = Path(__file__).resolve().parent
projects = sorted(p.parent for p in root.glob("*/project.json"))
assert len(projects) == 6, "Expected six analytics projects"
for folder in projects:
    run(folder.name)
    raw, clean = load(folder.name)
    raw.to_csv(folder / "dataset.csv", index=False)
    shutil.copy2(folder / "outputs" / "dashboard.html", folder / "dashboard.html")
    assert (folder / "dataset.csv").stat().st_size > 0
    assert (folder / "dashboard.html").stat().st_size > 0
    print(f"{folder.name}: {len(raw)} source rows; {len(clean)} analytical rows")
