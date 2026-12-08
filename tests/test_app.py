from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_home():
    r = client().get("/?name=Dev")
    assert r.status_code == 200
    assert b"Hello, Dev!" in r.data


def test_health():
    r = client().get("/health")
    assert r.json["status"] == "ok"


def test_create_task():
    r = client().post("/tasks", json={"title": "first"})
    assert r.status_code == 201
    assert r.json["id"] == 1


def test_create_task_removes_duplicate_tags():
    r = client().post("/tasks", json={"title": "second", "tags": ["urgent", "bug", "urgent"]})
    assert r.json["tags"] == ["urgent", "bug"]


def test_list_tasks():
    r = client().get("/tasks")
    assert len(r.json) == 2
