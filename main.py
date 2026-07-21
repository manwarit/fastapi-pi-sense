import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI(
    title="Centralized Server Temp Dashboard",
    # ใส่ root_path เพื่อให้รองรับ Nginx Reverse Proxy แบบ Sub-directory
    # ตอนรันบน Windows แบบ Local จะไม่มีผล แต่จะทำงานถูกต้องเมื่อผ่าน Nginx
    root_path="/fastapi-dashboard" 
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# ข้อมูล Server IP ทั้ง 3 เส้น
SERVERS = {
    "server1": {"name": "Server Room - Zone 1", "url": "http://172.16.54.91/"},
    "server2": {"name": "Server Room - Zone 2", "url": "http://172.16.54.92/"},
    "server3": {"name": "Server Room - Zone 3", "url": "http://172.16.54.93/"},
}

@app.get("/", response_class=HTMLResponse)
async def read_dashboard(request: Request, active_server: str = "server1"):
    # ตรวจสอบเผื่อกรอกค่าที่ไม่มีในระบบมา
    if active_server not in SERVERS:
        active_server = "server1"
        
    return templates.TemplateResponse(
    request=request,               # ดึง request ออกมาข้างนอกแบบนี้
    name="index.html",             # ระบุชื่อไฟล์ HTML
    context={                      # นำข้อมูลที่เหลือใส่ไว้ใน context
        "servers": SERVERS, 
        "active_server": active_server,
        "current_url": SERVERS[active_server]["url"]
    }
)