# LAN_Chat_App
Ứng dụng chat LAN nội bộ (Python Socket + Tkinter)
# 💬 Ứng Dụng Chat LAN Nội Bộ (LAN Chat App)

## 📘 Giới thiệu

Đây là ứng dụng **Chat nội bộ (LAN)** được viết bằng **Python**, cho phép nhiều người dùng trong cùng mạng LAN có thể **trao đổi tin nhắn thời gian thực**.  
Ứng dụng giúp người dùng **kết nối, giao tiếp nhanh chóng và an toàn** mà không cần Internet.

---

## ⚙️ Chức năng chính

✅ Gửi và nhận tin nhắn giữa các máy trong cùng mạng LAN  
✅ Giao diện người dùng (GUI) thân thiện sử dụng **Tkinter**  
✅ Cho phép **nhập tên người dùng** khi kết nối  
✅ Hiển thị danh sách người dùng đang online  
✅ Ghi lại toàn bộ lịch sử trò chuyện vào file `chat_log.txt`  
✅ Kết nối ổn định qua TCP socket (port mặc định: `5000`)

---

## 🧠 Kiến thức áp dụng

- **Lập trình mạng (socket TCP)**
- **Đa luồng (threading)** để xử lý song song gửi và nhận tin nhắn
- **Tkinter GUI** để tạo giao diện người dùng
- **I/O file** để lưu lịch sử chat

---

## 🖥️ Cấu trúc dự án
LAN_Chat_App/
│
├── server.py # Chương trình Server, quản lý kết nối & gửi tin
├── client.py # Giao diện chat cho người dùng
├── chat_log.txt # Lưu lịch sử tin nhắn
└── README.md # Tài liệu mô tả dự án

---

## 🚀 Cách chạy chương trình

### 1️⃣ Trên máy chủ (Server)
Mở terminal/cmd và chạy:

```bash
python server.py
2️⃣ Trên máy Client

Mở client.py trên các máy khác trong mạng LAN, nhập:

IP của Server

Tên người dùng

Rồi nhấn Kết nối để bắt đầu chat 💬

📡 Mô hình hoạt động
  Client A       Client B        Client C
     │               │               │
     └─────► Server ◄───────► Other Clients
                  (Trung tâm truyền tin)
