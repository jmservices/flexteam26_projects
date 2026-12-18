from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="hello-board")

MAX_NAME_LEN = 40

PAGE_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Hello from the coder</title>
</head>
<body>
<h1>Hello from the coder</h1>
<p>Current UTC time: {now} UTC</p>
<form id="hello-form">
  <label>Your name: <input id="hello-name" type="text" maxlength="40"></label>
  <button type="submit">Say hello</button>
</form>
<p id="hello-result" aria-live="polite"></p>
<script>
  document.getElementById('hello-form').addEventListener('submit', function (ev) {
    ev.preventDefault();
    var name = document.getElementById('hello-name').value;
    fetch('/api/hello?name=' + encodeURIComponent(name))
      .then(function (r) { return r.json(); })
      .then(function (data) {
        // textContent only: the greeting is never parsed as HTML.
        document.getElementById('hello-result').textContent = data.greeting;
      });
  });
</script>
<footer>Built and shipped by the hermes coder</footer>
</body>
</html>
"""


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    # replace(), not format(): the page template contains JS braces.
    return PAGE_TEMPLATE.replace("{now}", now)


@app.get("/api/hello")
def api_hello(name: str = "world") -> dict[str, str]:
    cleaned = name.strip()[:MAX_NAME_LEN] or "world"
    return {"greeting": f"Hello, {cleaned}!"}


@app.get("/api/time")
def api_time() -> dict[str, str]:
    return {"utc": datetime.now(timezone.utc).isoformat()}