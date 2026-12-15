import base64
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from codes.vulnerables.target_snippet import deserialize_object

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Insecure Deserialization Lab")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/api/deserialize")
async def deserialize(request: Request):
    form = await request.form()
    encoded = str(form.get("payload") or "").strip()
    if not encoded:
        return JSONResponse(status_code=400, content={"status": "error", "message": "Payload is required."})

    try:
        raw_payload = base64.b64decode(encoded, validate=True)
        result = deserialize_object(raw_payload)
        return JSONResponse({
            "status": "success",
            "type": type(result).__name__,
            "value": repr(result),
        })
    except Exception as exc:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "message": f"Deserialization failed: {exc}"},
        )


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000)
