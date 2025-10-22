import requests
import time

SERVER = "https://your-render-app.onrender.com"  # Replace with Render URL

# ---------------------
# PING
# ---------------------
start = time.time()
resp = requests.get(f"{SERVER}/ping")
ping = (time.time() - start) * 1000  # ms
print(f"Ping: {ping:.2f} ms")

# ---------------------
# DOWNLOAD SPEED
# ---------------------
size_mb = 5
start = time.time()
resp = requests.get(f"{SERVER}/download?size={size_mb}")
download_time = time.time() - start
download_mbps = (len(resp.content) * 8) / (download_time * 1e6)
print(f"Download Speed: {download_mbps:.2f} Mbps")

# ---------------------
# UPLOAD SPEED
# ---------------------
upload_data = b"x" * (5 * 1024 * 1024)  # 5 MB
start = time.time()
resp = requests.post(f"{SERVER}/upload", data=upload_data)
upload_time = time.time() - start
upload_mbps = (len(upload_data) * 8) / (upload_time * 1e6)
print(f"Upload Speed: {upload_mbps:.2f} Mbps")
