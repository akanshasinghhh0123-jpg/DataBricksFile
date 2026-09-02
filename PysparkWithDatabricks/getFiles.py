#!/usr/bin/env python3
"""Load JSON files using PySpark."""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from Utility import build_spark_session


def resolve_input_path(filename: str) -> Path:
    """Return the requested JSON file from the input directory if it exists."""
    input_dir = PROJECT_ROOT / "PysparkWithDatabricks" / "inputFiles"
    candidate = input_dir / filename
    if candidate.exists():
        return candidate

    for path in sorted(input_dir.glob("*.json")):
        if path.stem.lower() == Path(filename).stem.lower():
            return path

    raise FileNotFoundError(f"JSON file not found: {filename}")


spark = build_spark_session()
input_path_1 = resolve_input_path("singleline.json")
print("json for single line file")
df = spark.read.json(str(input_path_1))
df.show()

df.select(df.columns[1:5]).show()

# print("Json for multi line file")
# input_path_2 = resolve_input_path("multipleline.json")
# df2 = spark.read.json(str(input_path_2), multiLine=True)
# df2.show()

spark.stop()