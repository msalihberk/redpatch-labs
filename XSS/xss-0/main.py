from html import escape
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from codes.vulnerables.target_snippet import sanitize_comment

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Stored XSS Lab")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

FLAG = "redpatch{xss_stored_script_payload_18273}"
COMMENTS: list[dict[str, str]] = [
    {"author": "Alice", "message": "Welcome to the lab."},
]


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        {"comments": COMMENTS, "flag": FLAG},
    )


@app.post("/api/comments")
async def create_comment(request: Request):
    form = await request.form()
    author = str(form.get("author") or "Anonymous").strip()[:50]
    message = str(form.get("message") or "").strip()[:500]
    if not message:
        return JSONResponse(
            status_code=400,
            content={"status": "error", "message": "Comment cannot be empty."},
        )

    comment = {
        "author": escape(author),
        "message": sanitize_comment(message),
    }
    COMMENTS.append(comment)
    return JSONResponse({"status": "success", "comment": comment})


@app.get("/api/comments")
async def list_comments():
    return JSONResponse({"status": "success", "comments": COMMENTS})


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000)
