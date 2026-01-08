import socket
import threading
import os
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import hashlib


HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 5000))  


SECRET_KEY = b"my_super_secret_key"
KEY = hashlib.sha256(SECRET_KEY).digest()

def decrypt(data):
    iv = data[:16]
    cipher = AES.new(KEY, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(data[16:])
    pad_len = decrypted[-1]
    return decrypted[:-pad_len]

def handle_client(conn, addr):
    print(f"🔗 Connected: {addr}")
    try:
        while True:
            data = conn.recv(4096)
            if not data:
                break

            message = decrypt(data)
            print(f"[{addr}] Received:", message.decode(errors="ignore"))

    except Exception as e:
        print(f"[{addr}] Error:", e)

    finally:
        conn.close()
        print(f"❌ Disconnected: {addr}")


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(10)

print(f"🔐 Encrypted TCP Server running on port {PORT}")

while True:
    conn, addr = server.accept()
    threading.Thread(
        target=handle_client,
        args=(conn, addr),
        daemon=True
    ).start()
