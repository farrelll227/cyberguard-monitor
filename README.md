# 🛡️ CyberGuard Monitor: Real-Time Security Ingestion System

CyberGuard Monitor adalah sistem pemantauan keamanan siber berbasis **Event-Driven Architecture**. Sistem ini mampu menerima log trafik, menganalisis ancaman secara real-time (seperti SQL Injection dan XSS), menyimpannya ke database analitik, serta memberikan peringatan instan melalui Discord dan Dashboard interaktif.

---

## 🚀 Tech Stack

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/) (Python) - Performa tinggi & Asynchronous.
- **Database:** [ClickHouse](https://clickhouse.com/) - Database OLAP untuk pengolahan log skala besar.
- **Real-Time:** [WebSockets](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API) - Untuk pengiriman data instan ke Dashboard.
- **Alerting:** [Discord Webhook](https://discord.com/developers/docs/resources/webhook) - Notifikasi peringatan dini.
- **Containerization:** [Docker](https://www.docker.com/) & Docker Compose - Untuk manajemen infrastruktur yang konsisten.

---

## 🛠️ Arsitektur Sistem

1. **Log Ingestion:** Agen luar mengirimkan log via HTTP POST ke endpoint `/api/v1/log`.
2. **Threat Detection:** Backend menganalisis payload menggunakan regex engine untuk mendeteksi pola serangan.
3. **Data Persistence:** Log disimpan ke ClickHouse dengan skema yang dioptimalkan untuk audit.
4. **Live Broadcast:** Jika serangan terdeteksi, backend mengirimkan data via WebSockets ke Frontend Dashboard.
5. **Instant Alert:** Serangan dengan tingkat bahaya tinggi (Severity 3) memicu pengiriman pesan ke Discord Webhook.

---
👨‍💻 Author
[farrel]
Student of Informatics Engineering - 4th Semester

## 📦 Instalasi & Penggunaan

### 1. Prasyarat
- Docker & Docker Compose terinstal di komputer Anda.
- Webhook URL dari Channel Discord.

### 2. Konfigurasi Environment
Buat file `.env` di direktori root:
```env
DISCORD_WEBHOOK_URL=[https://discord.com/api/webhooks/your_id/your_token](https://discord.com/api/webhooks/your_id/your_token)

### 3. 📸 Preview
Discord Alert: Notifikasi rapi dengan format Embed (Judul, IP Sumber, dan Payload).

Dashboard: Interface hitam-hijau (Hacker Theme) yang otomatis memunculkan log saat serangan masuk.

ClickHouse: Data tersimpan secara permanen untuk keperluan analisis forensik digital.