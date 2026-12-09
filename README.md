# ♻️ Knowli – Recycling vs Non-Recycling AI

A 3-page learning app trained on your `recycle_and_non_recycle.xlsx` dataset.

| Page | What it does |
|------|--------------|
| 1 · About | What is recyclable / non-recyclable, golden rules, examples by material |
| 2 · Check | Type any material, the AI says Recyclable or Not, with confidence, bin, tip and reasons |
| 3 · Quiz | 10 random questions with instant feedback and a final score |

## Run in VS Code (Windows)

```powershell
cd knowli_recycling_nonrecycling
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements-dev.txt
python train.py          # cleans the Excel + trains the AI -> models/model.joblib
python server.py         # starts the app
```

Mac/Linux: activate with `source .venv/bin/activate`.
You can also press **F5** in VS Code and pick *Run server*.

## Links (local)

| | URL |
|---|---|
| **App (localhost)** | http://127.0.0.1:8000 |
| **API home** | http://127.0.0.1:8000/api |
| Health | GET http://127.0.0.1:8000/api/health |
| Predict | POST http://127.0.0.1:8000/api/predict `{"text": "glass jar"}` |
| Quiz | GET http://127.0.0.1:8000/api/quiz?n=10 |
| Check answer | POST http://127.0.0.1:8000/api/quiz/check `{"id": 5, "answer": true}` |

Try the API in a second terminal:

```powershell
curl.exe -X POST http://127.0.0.1:8000/api/predict -H "Content-Type: application/json" -d "{\"text\":\"greasy pizza box\"}"
```

Phone on the same Wi-Fi: `python make_qr.py`, then scan `reports/qr.png`.
Change the port: `set PORT=5000` before `python server.py`.

## Dataset cleaning (automatic, in `train.py`)

The Excel has 4,176 rows but only 681 unique usable items. Cleaning removes duplicates,
two pasted chat-text lines and ambiguous items. About 200 items are repeated filler
patterns ("Clean paperboard sleeves", "wax-coated tags"). They are used for training
but kept out of the quiz. Results are saved in `reports/metrics.json`.

**To improve the AI:** add more *different, real* items (e.g. "tetra pak carton", "cotton
t-shirt") to the Excel, then run `python train.py` again.

## Tests and Docker

```powershell
pytest
docker build -t knowli-recycle . ; docker run -p 8000:8000 knowli-recycle
```

## Structure

```
knowli/          data.py (cleaning) · model.py (AI) · knowledge.py (tips) · static/index.html (UI)
data/            your Excel + cleaned.csv     models/  model.joblib     reports/  metrics.json
server.py        Flask app + API              train.py  training        tests/    API tests
```

Recycling rules differ by city. The app gives general guidance only.
