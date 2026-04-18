import clickhouse_connect
import os
import time
from clickhouse_connect.driver.exceptions import OperationalError

def get_client():
    return clickhouse_connect.get_client(
        host=os.getenv("CLICKHOUSE_HOST", "clickhouse"),
        port=8123,
        username="default",
        password=os.getenv("CLICKHOUSE_PASSWORD", "password_cyber_123")
    )

def init_db():
    retries = 5
    while retries > 0:
        try:
            client = get_client()
            # Cek koneksi sederhana
            client.command("SELECT 1")
            
            # Buat Tabel
            client.command("""
                CREATE TABLE IF NOT EXISTS security_logs (
                    event_time DateTime64(3, 'Asia/Jakarta'),
                    source_ip String,
                    request_method String,
                    url String,
                    payload String,
                    threat_type String,
                    severity Enum8('low' = 1, 'medium' = 2, 'high' = 3)
                ) ENGINE = MergeTree()
                ORDER BY event_time
            """)
            print("✅ ClickHouse table initialized!")
            return # Keluar dari loop jika berhasil
        except (OperationalError, Exception) as e:
            retries -= 1
            print(f"🔄 Database belum siap, mencoba lagi ({5-retries}/5)...")
            time.sleep(5) # Tunggu 5 detik sebelum mencoba lagi
    
    print("❌ Gagal terhubung ke ClickHouse setelah beberapa percobaan.")