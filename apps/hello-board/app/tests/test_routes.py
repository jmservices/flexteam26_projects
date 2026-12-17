from datetime import datetime, timezone

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_index_html_page() -> None:
    r = client.get("/")
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/html")
    body = r.text
    assert "<title>Hello from the coder</title>" in body
    assert "Hello from the coder" in body
    # The page must show a UTC time string (year present, 'UTC' mentioned).
    assert "UTC" in body
    assert str(datetime.now(timezone.utc).year) in body


def test_api_time_returns_iso_utc() -> None:
    r = client.get("/api/time")
    assert r.status_code == 200
    data = r.json()
    assert set(data) == {"utc"}
    parsed = datetime.fromisoformat(data["utc"])
    assert parsed.tzinfo is not None
    assert parsed.utcoffset() == timezone.utc.utcoffset(None)
    # Sanity: the returned time is within a minute of now.
    drift = abs((datetime.now(timezone.utc) - parsed).total_seconds())
    assert drift < 60


def test_healthz_still_ok() -> None:
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}