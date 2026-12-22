import csv
from collections import Counter
from pathlib import Path

IRIS_CSV = Path(__file__).resolve().parent.parent / "data" / "iris.csv"


def test_iris_csv_shape_and_classes():
    with IRIS_CSV.open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 150
    assert list(rows[0].keys()) == [
        "sepal_length", "sepal_width", "petal_length", "petal_width", "species",
    ]
    assert Counter(r["species"] for r in rows) == {
        "Iris-setosa": 50, "Iris-versicolor": 50, "Iris-virginica": 50,
    }
    for r in rows:
        for col in ("sepal_length", "sepal_width", "petal_length", "petal_width"):
            assert float(r[col]) > 0
