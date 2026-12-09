import pytest
from server import app


@pytest.fixture
def c():
    return app.test_client()


def test_health(c):
    assert c.get("/api/health").json["status"] == "ok"


@pytest.mark.parametrize("text,rec", [("glass jar", True), ("aluminium can", True), ("used tissue", False),
                                      ("greasy pizza box", False), ("laminated paper", False)])
def test_known(c, text, rec):
    assert c.post("/api/predict", json={"text": text}).json["recyclable"] is rec


@pytest.mark.parametrize("text,rec", [("empty plastic ketchup bottle", True), ("banana peel", False)])
def test_unseen(c, text, rec):
    assert c.post("/api/predict", json={"text": text}).json["recyclable"] is rec


def test_bad_input(c):
    assert c.post("/api/predict", json={}).status_code == 400


def test_quiz_flow(c):
    qs = c.get("/api/quiz?n=6").json["questions"]
    assert len(qs) == 6
    r = c.post("/api/quiz/check", json={"id": qs[0]["id"], "answer": True}).json
    assert "correct" in r and "tip" in r


def test_page(c):
    assert b"Recycle" in c.get("/").data
