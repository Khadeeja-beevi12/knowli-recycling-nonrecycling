"""Load the Excel dataset and clean it (dedupe, drop junk lines, drop conflicts)."""
import re
import pandas as pd
from .config import XLSX, CSV

# Auto-generated filler patterns in the sheet ("clean paperboard sleeves", "wax-coated tags"...)
SYNTHETIC = re.compile(
    r"^(clean paperboard \w+|(adhesive|wax|resin|foil|plastic|pvc|metal|cloth)-(coated|laminated|lined) \w+)$"
)


def norm(s) -> str:
    return re.sub(r"\s+", " ", str(s).strip().lower())


def clean() -> pd.DataFrame:
    raw = pd.read_excel(XLSX)
    rows = []
    for col, label in (("Recyclable", 1), ("Non-Recyclable", 0)):
        for v in raw[col].dropna():
            t = norm(v)
            if len(t) > 60 or "dataset" in t or t.startswith("here is"):
                continue  # pasted chat text, not an item
            rows.append((t, label))
    df = pd.DataFrame(rows, columns=["item", "recyclable"]).drop_duplicates()
    df = df.drop_duplicates("item", keep=False)  # same item in both classes = ambiguous
    df["synthetic"] = df["item"].map(lambda t: bool(SYNTHETIC.match(t)))
    df = df.reset_index(drop=True)
    df.to_csv(CSV, index=False)
    return df


def load() -> pd.DataFrame:
    return pd.read_csv(CSV) if CSV.exists() else clean()
