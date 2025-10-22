from flask import Flask, request, jsonify
import time
import os

app = Flask(__name__)

# ---------------------
# PING (latency)
# ---------------------
@app.route("/ping", methods=["GET"])
def ping():
    start = time.time()
    return jsonify({"pong": True, "timestamp": time.time()})

# ---------------------
# DOWNLOAD SPEED (server sends data)
# ---------------------
@app.route("/download", methods=["GET"])
def download():
    size_mb = int(request.args.get("size", 10))  # size in MB
    data = os.urandom(size_mb * 1024 * 1024)     # generate random bytes
    return data

# ---------------------
# UPLOAD SPEED (client sends data)
# ---------------------
@app.route("/upload", methods=["POST"])
def upload():
    start = time.time()
    uploaded_bytes = len(request.data)
    duration = time.time() - start
    return jsonify({
        "received_bytes": uploaded_bytes,
        "duration_sec": duration
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)
