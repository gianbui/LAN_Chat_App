# client_gui.py
import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext, messagebox
import datetime

# Thông tin kết nối
PORT = 5555

def timestamp():
    return datetime.datetime.now().strftime("%H:%M:%S")

class ChatClient:
    def __init__(self, host, nickname, root):
        self.host = host
        self.nickname = nickname
        self.root = root
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.sock.connect((self.host, PORT))
        except Exception as e:
            messagebox.showerror("Kết nối thất bại", f"Không thể kết nối tới {host}:{PORT}\n{e}")
            raise

        # Gửi nickname (lần đầu)
        self.sock.sendall(self.nickname.encode('utf-8'))

        self.build_gui()
        self.running = True
        threading.Thread(target=self.receive_loop, daemon=True).start()

    def build_gui(self):
        self.root.title(f"Chat LAN - {self.nickname} ({self.host})")
        self.root.geometry("520x500")

        self.txt_display = scrolledtext.ScrolledText(self.root, state='disabled', wrap='word')
        self.txt_display.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        bottom_frame = tk.Frame(self.root)
        bottom_frame.pack(fill=tk.X, padx=10, pady=6)

        self.entry_msg = tk.Entry(bottom_frame)
        self.entry_msg.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,6))
        self.entry_msg.bind("<Return>", lambda e: self.send_message())

        btn_send = tk.Button(bottom_frame, text="Gửi", width=8, command=self.send_message)
        btn_send.pack(side=tk.RIGHT)

        # Menu thoát
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def append_message(self, text):
        self.txt_display.configure(state='normal')
        self.txt_display.insert(tk.END, text + "\n")
        self.txt_display.configure(state='disabled')
        self.txt_display.yview(tk.END)

    def receive_loop(self):
        try:
            while True:
                data = self.sock.recv(4096)
                if not data:
                    break
                text = data.decode('utf-8', errors='replace')
                self.append_message(f"[{timestamp()}] {text}")
        except Exception as e:
            print("Lỗi nhận:", e)
        finally:
            self.append_message("⚠️ Ngắt kết nối tới server.")
            try:
                self.sock.close()
            except: pass

    def send_message(self):
        msg = self.entry_msg.get().strip()
        if not msg:
            return
        try:
            self.sock.sendall(msg.encode('utf-8'))
            # Hiển thị ngay ở client gửi
            self.append_message(f"[{timestamp()}] Bạn: {msg}")
            self.entry_msg.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Lỗi gửi", str(e))
            try:
                self.sock.close()
            except: pass

    def on_close(self):
        try:
            self.sock.close()
        except: pass
        self.root.destroy()

def start_client_ui():
    # Lấy IP server và nickname qua dialog trước khi tạo GUI chính
    root = tk.Tk()
    root.withdraw()  # ẩn window gốc để hiện dialog nhập
    host = simpledialog.askstring("IP Server", "Nhập địa chỉ IP server:", parent=root)
    if not host:
        return
    nickname = simpledialog.askstring("Tên người dùng", "Nhập tên (nickname):", parent=root)
    if not nickname:
        return
    root.deiconify()
    try:
        app = ChatClient(host, nickname, root)
        root.mainloop()
    except Exception:
        root.destroy()

if __name__ == "__main__":
    start_client_ui()
