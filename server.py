# server.py
import socket
import threading
import datetime

HOST = '0.0.0.0'   # lắng nghe trên tất cả interface
PORT = 5555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #TCP
server.bind((HOST, PORT))
server.listen(100)
print(f" Server đang chạy trên {HOST}:{PORT}")

clients_lock = threading.Lock()
clients = {}  # socket -> name

LOGFILE = "chat_log.txt"

def log(message: str):
    t = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOGFILE, "a", encoding="utf-8") as f:
        f.write(f"[{t}] {message}\n")

def broadcast(msg_bytes: bytes, exclude_sock=None):
    """Gửi msg_bytes tới tất cả client, trừ exclude_sock (nếu có)."""
    with clients_lock:
        dead = []
        for sock in clients:
            if sock is exclude_sock:
                continue
            try:
                sock.sendall(msg_bytes)
            except Exception as e:
                print("Lỗi gửi tới client:", e)
                dead.append(sock)
        for d in dead:
            if d in clients:
                del clients[d]

def handle_client(client_sock, addr):
    try:
        # Bước 1: client gửi nickname ngay sau connect
        name_bytes = client_sock.recv(1024)
        if not name_bytes:
            client_sock.close()
            return
        name = name_bytes.decode('utf-8').strip()
        with clients_lock:
            clients[client_sock] = name

        join_msg = f"🔔 {name} đã tham gia phòng chat."
        print(join_msg)
        log(join_msg)
        broadcast(join_msg.encode('utf-8'))

        # Nhận và phát tin nhắn
        while True:
            data = client_sock.recv(4096)
            if not data:
                break
            text = data.decode('utf-8', errors='replace')
            msg = f"{name}: {text}"
            print(msg)
            log(msg)
            broadcast(msg.encode('utf-8'), exclude_sock=client_sock)
    except Exception as e:
        print("Lỗi xử lý client:", e)
    finally:
        # client rời
        with clients_lock:
            left_name = clients.get(client_sock, "<unknown>")
            if client_sock in clients:
                del clients[client_sock]
        leave_msg = f" {left_name} đã rời phòng chat."
        print(leave_msg)
        log(leave_msg)
        broadcast(leave_msg.encode('utf-8'))
        try:
            client_sock.close()
        except:
            pass

def accept_loop():
    while True:
        client_sock, addr = server.accept()
        print("📡 Kết nối từ", addr)
        thread = threading.Thread(target=handle_client, args=(client_sock, addr), daemon=True)
        thread.start()

if __name__ == "__main__":
    print("Server ready. Ctrl+C để dừng.")
    try:
        accept_loop()
    except KeyboardInterrupt:
        print("Đang tắt server...")
    finally:
        server.close()
