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


def test_api_hello_default_name() -> None:
    r = client.get("/api/hello")
    assert r.status_code == 200
    assert r.json() == {"greeting": "Hello, world!"}


def test_api_hello_given_name_is_trimmed() -> None:
    r = client.get("/api/hello", params={"name": "  Jev  "})
    assert r.status_code == 200
    assert r.json() == {"greeting": "Hello, Jev!"}


def test_api_hello_over_long_name_truncated_to_40_chars() -> None:
    r = client.get("/api/hello", params={"name": "x" * 50})
    assert r.status_code == 200
    assert r.json() == {"greeting": "Hello, " + "x" * 40 + "!"}


def test_index_page_has_hello_form() -> None:
    r = client.get("/")
    assert r.status_code == 200
    body = r.text
    assert "<form" in body
    assert "/api/hello" in body
    # The greeting must be rendered as text, never as HTML.
    assert "textContent" in body


def test_index_page_has_footer() -> None:
    r = client.get("/")
    assert r.status_code == 200
    assert "Built and shipped by the hermes coder" in r.text