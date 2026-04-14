from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import paramiko
import config

app = FastAPI(title="SSH 远程执行代理")
templates = Jinja2Templates(directory="templates")


def execute_ssh_command(command: str) -> dict:
    """通过 SSH 执行远程命令"""
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    
    try:
        client.connect(
            hostname=config.SSH_HOST,
            port=config.SSH_PORT,
            username=config.SSH_USER,
            password=config.SSH_PASSWORD,
            timeout=10
        )
        
        stdin, stdout, stderr = client.exec_command(command)
        
        result = {
            "success": True,
            "command": command,
            "stdout": stdout.read().decode('utf-8', errors='replace'),
            "stderr": stderr.read().decode('utf-8', errors='replace'),
            "exit_code": stdout.channel.recv_exit_status()
        }
        
    except Exception as e:
        result = {
            "success": False,
            "command": command,
            "error": str(e)
        }
    finally:
        client.close()
    
    return result


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """主页"""
    return templates.TemplateResponse("index.html", {
        "request": request,
        "host": config.SSH_HOST
    })


@app.post("/execute", response_class=HTMLResponse)
async def execute(request: Request, command: str = Form(...)):
    """执行命令"""
    result = execute_ssh_command(command)
    return templates.TemplateResponse("result.html", {
        "request": request,
        "result": result
    })


@app.get("/api/execute")
async def api_execute(command: str):
    """API 接口执行命令"""
    return execute_ssh_command(command)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.WEB_HOST, port=config.WEB_PORT)
