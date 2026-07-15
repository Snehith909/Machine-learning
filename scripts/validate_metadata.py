import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "models" / "model_metadata.json"


def fail(msg: str):
    print("ERROR:", msg)
    sys.exit(2)


def main():
    if not META.exists():
        fail(f"metadata file not found at {META}")

    try:
        data = json.loads(META.read_text(encoding="utf-8"))
    except Exception as e:
        fail(f"failed to parse JSON: {e}")

    required = [
        "trained_at", "model_type", "hyperparameters",
        "train_rows", "test_rows", "metrics", "feature_columns",
    ]
    missing = [k for k in required if k not in data]
    if missing:
        fail(f"missing required keys: {missing}")

    if not isinstance(data["feature_columns"], list) or len(data["feature_columns"]) == 0:
        fail("feature_columns must be a non-empty list")

    if not isinstance(data["metrics"], dict) or len(data["metrics"]) == 0:
        fail("metrics must be a non-empty dict")

    print("Metadata looks valid:")
    print(f"  trained_at: {data['trained_at']}")
    print(f"  model_type: {data['model_type']}")
    print(f"  train_rows/test_rows: {data['train_rows']}/{data['test_rows']}")
    print(f"  metrics: {', '.join(data['metrics'].keys())}")


if __name__ == '__main__':
    main()
