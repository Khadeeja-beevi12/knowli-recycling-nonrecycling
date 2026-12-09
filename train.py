"""Clean the Excel dataset, evaluate, train on everything and save models/model.joblib."""
import joblib
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from knowli import data as D
from knowli.config import MODEL
from knowli.model import build, save_metrics


def main():
    df = D.clean()
    tr, te = train_test_split(df, test_size=0.2, stratify=df.recyclable, random_state=42)
    pipe = build().fit(tr.item, tr.recyclable)
    pred = pipe.predict(te.item)
    real = te[~te.synthetic]
    rp = pipe.predict(real.item)
    m = {
        "rows_in_excel": 4176, "unique_items_after_cleaning": len(df),
        "recyclable": int(df.recyclable.sum()), "non_recyclable": int((1 - df.recyclable).sum()),
        "filler_items": int(df.synthetic.sum()), "natural_items": int((~df.synthetic).sum()),
        "holdout_accuracy": round(accuracy_score(te.recyclable, pred), 3),
        "holdout_f1": round(f1_score(te.recyclable, pred), 3),
        "holdout_accuracy_natural_items_only": round(accuracy_score(real.recyclable, rp), 3),
    }
    final = build().fit(df.item, df.recyclable)
    joblib.dump({"pipe": final, "known": dict(zip(df.item, df.recyclable)), "metrics": m}, MODEL)
    save_metrics(m)
    print(m)


if __name__ == "__main__":
    main()
