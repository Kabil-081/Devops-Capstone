import importlib


def test_home(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    monkeypatch.setenv("GREETING", "Hello Test")

    import app
    importlib.reload(app)

    client = app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello Test! Visits: 1" in response.data
    assert (tmp_path / "visits.txt").read_text() == "1"
