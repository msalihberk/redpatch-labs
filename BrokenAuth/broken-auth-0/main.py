import sqlite3
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Header, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from codes.vulnerables.target_snippet import authenticate, get_admin_data

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="Broken Authentication Lab")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
DB_PATH = BASE_DIR / "users.db"


def init_db() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)"
        )
        connection.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("admin", "admin-secret"),
        )
        connection.execute(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            ("alice", "password123"),
        )


init_db()


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html")


@app.post("/api/login")
async def login(request: Request):
    form = await request.form()
    username = str(form.get("username") or "")
    password = str(form.get("password") or "")
    token = authenticate(DB_PATH, username, password)
    if token is None:
        return JSONResponse(status_code=401, content={"status": "error", "message": "Invalid credentials."})
    return JSONResponse({"status": "success", "session_token": token})


@app.get("/api/admin")
async def admin(x_session_token: str | None = Header(default=None)):
    data = get_admin_data(x_session_token)
    if data is None:
        return JSONResponse(status_code=403, content={"status": "error", "message": "Forbidden."})
    return JSONResponse({"status": "success", "data": data})


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000)
