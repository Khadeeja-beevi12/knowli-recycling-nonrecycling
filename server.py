import os
from flask import Flask, jsonify, request, send_from_directory
from knowli import knowledge as K
from knowli.config import STATIC
from knowli.model import Engine

app = Flask(__name__, static_folder=str(STATIC), static_url_path="/static")
engine = Engine.load()


@app.get("/")
def home():
    return send_from_directory(STATIC, "index.html")


@app.get("/api")
def index():
    return jsonify(name="Knowli Recycling AI", endpoints={
        "GET /api/health": "status", "GET /api/info": "about content + dataset stats",
        "POST /api/predict": '{"text": "glass jar"}', "GET /api/quiz?n=10": "quiz questions",
        "POST /api/quiz/check": '{"id": 12, "answer": true}'})


@app.get("/api/health")
def health():
    return jsonify(status="ok", metrics=engine.metrics)


@app.get("/api/info")
def info():
    return jsonify(**K.ABOUT, examples=K.EXAMPLES, stats=engine.metrics)


@app.post("/api/predict")
def predict():
    text = str((request.get_json(silent=True) or {}).get("text", "")).strip()
    if not text or len(text) > 80:
        return jsonify(error="Send JSON like {\"text\": \"glass jar\"} (1-80 characters)."), 400
    return jsonify(engine.predict(text))


@app.get("/api/quiz")
def quiz():
    return jsonify(questions=engine.quiz(request.args.get("n", 10, type=int)))


@app.post("/api/quiz/check")
def quiz_check():
    b = request.get_json(silent=True) or {}
    try:
        return jsonify(engine.check(int(b["id"]), bool(b["answer"])))
    except (KeyError, ValueError, IndexError):
        return jsonify(error="Send {\"id\": <number>, \"answer\": true|false}"), 400


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"\n  App  : http://127.0.0.1:{port}\n  API  : http://127.0.0.1:{port}/api\n")
    app.run(host="0.0.0.0", port=port, debug=False)
