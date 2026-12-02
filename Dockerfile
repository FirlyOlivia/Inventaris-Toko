# Image dasar Python versi ringan
FROM python:3.12-slim

# Folder kerja di dalam container
WORKDIR /app

# Salin requirements dulu agar layer cache Docker efisien
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Salin seluruh source code
COPY . .

# Port yang dipakai aplikasi
EXPOSE 5000

# Jalankan dengan gunicorn (server production)
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
