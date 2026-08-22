import sqlite3
import uvicorn
from pathlib import Path
from fastapi import FastAPI, Request, status
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from codes.vulnerables.target_snippet import fetch_user_profile

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="IDOR Lab Submodule")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MOCK_LOGGED_IN_USER_ID = 2

def init_db():
    conn = sqlite3.connect(BASE_DIR / "vulnerable.db")
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS users")
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT,
            credit_card TEXT,
            secret_notes TEXT
        )
    """)
    cursor.execute(
        "INSERT INTO users (username, email, credit_card, secret_notes) VALUES "
        "('admin', 'admin@redpatch.local', '4532-XXXX-XXXX-9981', 'redpatch{idor_admin_vault_compromised_98123}')"
    )
    cursor.execute(
        "INSERT INTO users (username, email, credit_card, secret_notes) VALUES "
        "('john', 'john@redpatch.local', '4111-XXXX-XXXX-1111', 'Personal Note: Buy milk on Friday.')"
    )
    cursor.execute(
        "INSERT INTO users (username, email, credit_card, secret_notes) VALUES "
        "('mike', 'mike@redpatch.local', '4444-XXXX-XXXX-1812', 'Personal Note: Hello World!')"
    )
    conn.commit()
    conn.close()

init_db()

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"current_user_id": MOCK_LOGGED_IN_USER_ID}
    )

@app.get("/api/profile")
async def get_profile(request: Request, user_id: int):
    user = fetch_user_profile(user_id, MOCK_LOGGED_IN_USER_ID)
    
    if user == "UNAUTHORIZED":
        return JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={"status": "error", "message": "Access Denied: You are not authorized to view this resource."}
        )
    
    if user:
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={
                "status": "success",
                "message": "Profile retrieved successfully!",
                "data": {
                    "id": user[0],
                    "username": user[1],
                    "email": user[2],
                    "credit_card": user[3],
                    "secret_notes": user[4]
                }
            }
        )
        
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"status": "fail", "message": "User profile not found."}
    )

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)
