# Gunakan base image Python yang ringan
FROM python:3.10-slim

# Instal tools sistem (Nmap diperlukan untuk fitur network scanning)
RUN apt-get update && apt-get install -y \
    nmap \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Set working directory di dalam container
WORKDIR /app

# Copy file requirements terlebih dahulu (optimasi cache layer Docker)
COPY requirements.txt .

# Instal library Python
RUN pip install --no-cache-dir -r requirements.txt

# Copy seluruh kode aplikasi ke dalam container
COPY . .

# Expose port FastAPI
EXPOSE 8000

# Jalankan aplikasi dengan Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]