from pathlib import Path
import uvicorn
from fastapi import FastAPI, Request, UploadFile
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from codes.vulnerables.target_snippet import save_upload

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Insecure File Upload Lab")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/uploads", StaticFiles(directory=UPLOAD_DIR), name="uploads")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/api/upload")
async def upload(file: UploadFile):
    content = await file.read()
    if not content:
        return JSONResponse(status_code=400, content={"status": "error", "message": "File is empty."})

    try:
        saved_name = save_upload(UPLOAD_DIR, file.filename or "unnamed.bin", content)
        return JSONResponse({
            "status": "success",
            "filename": saved_name,
            "url": f"/uploads/{saved_name}",
        })
    except ValueError as exc:
        return JSONResponse(status_code=400, content={"status": "error", "message": str(exc)})


@app.get("/api/flag")
async def flag():
    return JSONResponse({"flag": "redpatch{insecure_upload_webshell_31976}"})


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000)
