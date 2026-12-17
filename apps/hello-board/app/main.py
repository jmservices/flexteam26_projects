from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="hello-board")

PAGE_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Hello from the coder</title>
</head>
<body>
<h1>Hello from the coder</h1>
<p>Current UTC time: {now} UTC</p>
</body>
</html>
"""


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    return PAGE_TEMPLATE.format(now=now)


@app.get("/api/time")
def api_time() -> dict[str, str]:
    return {"utc": datetime.now(timezone.utc).isoformat()}