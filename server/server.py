import socket
import threading
import time

HOST = '0.0.0.0'
PORT = 5050
BUFFER_SIZE = 1024 * 64

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr}")
    try:
        mode = conn.recv(1024).decode()
        if mode == "PING":
            conn.send(b"PONG")
        elif mode == "DOWNLOAD":
            data = b'0' * BUFFER_SIZE
            start = time.time()
            while time.time() - start < 10:
                conn.sendall(data)
        elif mode == "UPLOAD":
            total = 0
            start = time.time()
            while True:
                chunk = conn.recv(BUFFER_SIZE)
                if not chunk:
                    break
                total += len(chunk)
            duration = time.time() - start
            speed_mbps = (total * 8) / (duration * 1024 * 1024)
            conn.sendall(f"{speed_mbps:.2f}".encode())
    except Exception as e:
        print(f"Error: {e}")
    conn.close()
    print(f"[DISCONNECTED] {addr}")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"[LISTENING] Server is running on port {PORT}")
    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()
