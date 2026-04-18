from fastapi import FastAPI, BackgroundTasks, WebSocket, WebSocketDisconnect
from app.core.notifier import send_discord_alert  # PASTIKAN INI SUDAH DISCORD
from app.db.session import init_db, get_client
from app.core.detector import analyze_threat
from app.websocket.manager import manager
from datetime import datetime
import asyncio

app = FastAPI(title="CyberGuard Monitor")

@app.on_event("startup")
async def startup_event():
    init_db()

@app.websocket("/ws/alerts")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

def process_log(source_ip: str, url: str, payload: str):
    threat_type, severity = analyze_threat(payload)
    now = datetime.now()
    
    # Broadcast ke WebSocket
    log_data = {
        "time": now.strftime("%H:%M:%S"),
        "ip": source_ip,
        "url": url,
        "threat": threat_type,
        "severity": severity,
        "payload": payload
    }
    
    # Gunakan try-except agar jika satu proses gagal, yang lain tetap jalan
    try:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(manager.broadcast(log_data))
    except Exception as e:
        print(f"❌ WebSocket Broadcast Error: {e}")

    # Simpan ke ClickHouse
    try:
        client = get_client()
        data = [[now, source_ip, "POST", url, payload, threat_type, severity]]
        client.insert('security_logs', data, column_names=[
            'event_time', 'source_ip', 'request_method', 'url', 'payload', 'threat_type', 'severity'
        ])
    except Exception as e:
        print(f"❌ ClickHouse Error: {e}")

    # Notifikasi Discord
    if severity == 3:
        try:
            print(f"⚠️ ALERT: {threat_type} detected from {source_ip}!")
            # PASTIKAN NAMA FUNGSI INI SESUAI DENGAN DI NOTIFIER.PY
            send_discord_alert(threat_type, source_ip, payload)
        except Exception as e:
            print(f"❌ Discord Alert Error: {e}")

@app.post("/api/v1/log")
async def ingest_log(source_ip: str, url: str, payload: str, background_tasks: BackgroundTasks):
    background_tasks.add_task(process_log, source_ip, url, payload)
    return {"status": "received", "timestamp": datetime.now()}