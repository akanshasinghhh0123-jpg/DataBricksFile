
import sys
from pathlib import Path
from pyspark.sql.functions import when, lit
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
input_path_1 = resolve_input_path("customers.csv")
print("CSV for single line file")
df = spark.read.csv(str(input_path_1), header=True)
df.show()
#print("withcolumn - creation of new column")
# df.withColumn("Premium Member", when(df["membership"] == "Gold", "Yes").when(df["membership"] == "Silver", "Yes").otherwise("No")).show()
#print("withcolumn - creation of new column and filled with literal value    ")
#df.withColumn("Mall",lit("Walmart")).show() 
#print("withcolumn - update existing schema   ")
#df.printSchema()
#df.withColumn("customer_id", df["customer_id"].cast("int")).printSchema()

# rename column
#df.withColumnRenamed("customer_id", "customer_id_renamed").show() 

#Filter
df.filter((df["membership"] == "Gold")I(df["membership"] == "Silver")).show()












spark.stop()