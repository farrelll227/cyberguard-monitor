import requests
import os
from datetime import datetime

def send_discord_alert(threat_type: str, ip: str, payload: str):
    """
    Mengirimkan notifikasi ancaman keamanan ke channel Discord.
    Pastikan DISCORD_WEBHOOK_URL sudah ada di file .env Anda.
    """
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")
    
    if not webhook_url:
        print("❌ Error: DISCORD_WEBHOOK_URL tidak ditemukan di environment variables.")
        return

    # Warna merah (Decimal: 15548997) untuk menandakan alert bahaya
    data = {
        "username": "CyberGuard Sentinel",
        "avatar_url": "https://cdn-icons-png.flaticon.com/512/1041/1041916.png",
        "embeds": [
            {
                "title": "🚨 SECURITY THREAT DETECTED",
                "description": "Sistem deteksi dini mendeteksi aktivitas mencurigakan pada infrastruktur.",
                "color": 15548997,
                "fields": [
                    {
                        "name": "🛡️ Jenis Ancaman",
                        "value": f"**{threat_type}**",
                        "inline": True
                    },
                    {
                        "name": "🌐 IP Sumber",
                        "value": f"`{ip}`",
                        "inline": True
                    },
                    {
                        "name": "💾 Payload Berbahaya",
                        "value": f"```sql\n{payload}\n```",
                        "inline": False
                    }
                ],
                "footer": {
                    "text": f"CyberGuard Monitor | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
                }
            }
        ]
    }

    try:
        # Kirim data ke Discord menggunakan metode POST
        response = requests.post(webhook_url, json=data)
        
        # Discord mengembalikan status 204 No Content jika sukses lewat Webhook
        if response.status_code == 204:
            print(f"✅ Notifikasi Discord terkirim untuk ancaman: {threat_type}")
        else:
            print(f"❌ Gagal mengirim ke Discord: {response.status_code} - {response.text}")
            
    except Exception as e:
        print(f"❌ Error saat eksekusi notifikasi Discord: {e}")