import json
import joblib
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion, Pipeline
from . import data as D, knowledge as K
from .config import MODEL, METRICS


def build() -> Pipeline:
    feats = FeatureUnion([
        ("word", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), sublinear_tf=True)),
    ])
    return Pipeline([("f", feats), ("clf", LogisticRegression(C=8, max_iter=3000, class_weight="balanced"))])


class Engine:
    def __init__(self, pipe, known, df, metrics):
        self.pipe, self.known, self.df, self.metrics = pipe, known, df, metrics
        self.pool = df[~df["synthetic"]].reset_index(drop=True)  # natural items for the quiz

    @classmethod
    def load(cls):
        if not MODEL.exists():
            from train import main
            main()
        b = joblib.load(MODEL)
        return cls(b["pipe"], b["known"], D.load(), b["metrics"])

    def predict(self, text: str) -> dict:
        t = D.norm(text)
        if t in self.known:
            rec, conf, src = bool(self.known[t]), 0.99, "dataset"
        else:
            p = self.pipe.predict_proba([t])[0][1]
            rec, conf, src = bool(p >= 0.5), float(max(p, 1 - p)), "model"
        return {"item": t, "recyclable": rec, "label": "Recyclable" if rec else "Non-Recyclable",
                "confidence": round(conf, 3), "source": src, "unsure": conf < 0.7,
                **K.material_info(t, rec), "reasons": K.reasons(t, rec)}

    def quiz(self, n: int):
        n = max(2, min(n, 30))
        pos = self.pool[self.pool.recyclable == 1].sample(n // 2)
        neg = self.pool[self.pool.recyclable == 0].sample(n - n // 2)
        qs = pd.concat([pos, neg]).sample(frac=1)
        return [{"id": int(i), "item": r["item"].capitalize()} for i, r in qs.iterrows()]

    def check(self, qid: int, answer: bool) -> dict:
        row = self.pool.iloc[qid]
        truth = bool(row["recyclable"])
        return {"correct": truth == answer, "answer": truth, "item": row["item"].capitalize(),
                **K.material_info(row["item"], truth)}


def save_metrics(m):
    METRICS.write_text(json.dumps(m, indent=2))
