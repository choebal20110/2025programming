import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP_FILE = ROOT / "app.py"
DATA_FILE = ROOT / "data" / "data.json"


class SampleDataExtractor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.sample_data = None

    def visit_Assign(self, node: ast.Assign) -> None:
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id == "SAMPLE_DATA":
                self.sample_data = ast.literal_eval(node.value)
                return
        self.generic_visit(node)


def load_sample_data() -> dict:
    source = APP_FILE.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(APP_FILE))
    extractor = SampleDataExtractor()
    extractor.visit(tree)
    if extractor.sample_data is None:
        raise RuntimeError("SAMPLE_DATA not found in app.py")
    return extractor.sample_data


def main() -> None:
    data = load_sample_data()
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()

