from app import app

def test_home_page():
    assert app.test_client().get("/").status_code == 200

def test_health():
    r = app.test_client().get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "healthy"

def test_add_and_list_student():
    c = app.test_client()
    r = c.post("/api/students", json={"name": "Keshav", "course": "CSE"})
    assert r.status_code == 201
    assert any(s["name"] == "Keshav" for s in c.get("/api/students").get_json())

def test_add_student_validation():
    r = app.test_client().post("/api/students", json={"name": ""})
    assert r.status_code == 400