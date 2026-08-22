import subprocess
import uvicorn
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
from fastapi import FastAPI, Request, status
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from codes.vulnerables.target_snippet import execute_command as vulnerable_execute_command

app = FastAPI(title="Command Injection Lab Submodule")

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"result": None})

def responds_with_html(request: Request) -> bool:
    """Return the lab UI after a browser form navigation into the iframe."""
    return "text/html" in request.headers.get("accept", "").lower()

def command_response(request: Request, result: dict, status_code: int):
    if responds_with_html(request):
        return templates.TemplateResponse(
            request,
            "index.html",
            {"result": result, "result_status_code": status_code},
            status_code=status_code,
        )
    return JSONResponse(status_code=status_code, content=result)

@app.post("/execute-vulnerable")
async def execute_vulnerable(request: Request):
    form_data = await request.form()
    target_host = form_data.get("host")

    output, command_run, exit_code = vulnerable_execute_command(target_host)

    try:
        if exit_code == 0:
            return command_response(
                request,
                {
                    "status": "success",
                    "message": "Command executed successfully!",
                    "output": output,
                    "executed_command": command_run,
                },
                status.HTTP_200_OK,
            )
        return command_response(
            request,
            {
                "status": "fail",
                "message": "Command execution returned non-zero exit status.",
                "output": output,
                "executed_command": command_run,
            },
            status.HTTP_400_BAD_REQUEST,
        )
    except Exception as e:
        return command_response(
            request,
            {
                "status": "error",
                "error": str(e),
                "executed_command": command_run,
            },
            status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)
    