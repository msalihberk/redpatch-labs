from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from codes.vulnerables.target_snippet import read_document

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Local File Inclusion Lab")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.get("/api/read")
async def read(filename: str = "welcome.txt"):
    try:
        content = read_document(filename)
        return JSONResponse({"status": "success", "filename": filename, "content": content})
    except FileNotFoundError:
        return JSONResponse(
            status_code=404,
            content={"status": "error", "message": "Document not found."},
        )
    except Exception as exc:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "message": str(exc)},
        )


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000)
