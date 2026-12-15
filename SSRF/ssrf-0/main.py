from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from codes.vulnerables.target_snippet import fetch_url

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="SSRF Lab")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
FLAG = "redpatch{ssrf_internal_admin_metadata_64392}"


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/api/fetch")
async def fetch(request: Request):
    form = await request.form()
    url = str(form.get("url") or "").strip()
    if not url:
        return JSONResponse(status_code=400, content={"status": "error", "message": "URL is required."})

    try:
        status_code, body = await fetch_url(url)
        return JSONResponse({
            "status": "success",
            "requested_url": url,
            "upstream_status": status_code,
            "body": body,
        })
    except Exception as exc:
        return JSONResponse(status_code=400, content={"status": "error", "message": str(exc)})


@app.get("/api/internal/admin")
async def internal_admin():
    return JSONResponse({"service": "internal-admin", "flag": FLAG})


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000)
