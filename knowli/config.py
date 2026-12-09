from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "data" / "recycle_and_non_recycle.xlsx"
CSV = ROOT / "data" / "cleaned.csv"
MODEL = ROOT / "models" / "model.joblib"
METRICS = ROOT / "reports" / "metrics.json"
STATIC = ROOT / "knowli" / "static"
