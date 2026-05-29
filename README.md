# Banking AI Agent

## Tổng Quan

Hệ thống Banking AI Agent được triển khai theo kiến trúc microservice. Các thành phần chính gồm:

- Backend/API Gateway bằng FastAPI
- Intent Service chạy riêng qua gRPC
- Frontend giao diện web đơn giản
- Ollama service để sinh phản hồi

Mục tiêu của hệ thống là nhận tin nhắn khách hàng, dự đoán intent, xử lý theo workflow agent và trả về kết quả có cấu trúc.

Frontend không phải là một trang lớn hay dashboard phức tạp. Nó chỉ là giao diện web đơn giản để nhập message, bấm nút chạy agent và xem JSON kết quả trả về từ backend.

## Cách Chạy

### 1. Chỉ khi sửa file `.proto` thì sinh lại stub gRPC

```powershell
python -m grpc_tools.protoc -I intent_service --python_out=intent_service --grpc_python_out=intent_service intent_service/intent_service.proto
```

### 2. Chạy từng service bằng 3 terminal riêng

Terminal 1:

```powershell
python -m intent_service.server
```

Terminal 2:

```powershell
python run.py
```

Terminal 3:

```powershell
streamlit run frontend/main.py --server.address=localhost --server.port=8501
```

### 3. Chạy toàn bộ bằng Docker Compose

```powershell
docker compose up --build
```

Lưu ý: trước khi chạy lệnh này, hãy mở Docker Desktop và bảo đảm Docker Engine đang chạy. Nếu chưa bật Docker Desktop thì sẽ gặp lỗi không kết nối được tới `dockerDesktopLinuxEngine`.

### 4. Build Docker images riêng lẻ

Nếu cần build từng image để kiểm tra:

```powershell
docker build -f backend/Dockerfile -t banking-backend .
docker build -f intent_service/Dockerfile -t intent-service .
docker build -f frontend/Dockerfile -t banking-frontend .
```

## Ollama Trên Colab

Nếu bạn chạy Ollama trên Google Colab qua notebook trong thư mục `deploy/`, trình tự đúng là:

1. Cài Ollama.
2. Chạy `ollama serve` trong nền.
3. Pull model bằng `ollama pull gpt-oss:20b`.
4. Mở tunnel Pinggy bằng lệnh:

```bash
ssh -p 443 -R0:localhost:11434 qr@a.pinggy.io
```

Sau đó backend sẽ trỏ `OLLAMA_BASE_URL` tới URL Pinggy thay vì `localhost`.

## Địa Chỉ Truy Cập

- Backend health: http://localhost:8000/health
- Backend config: http://localhost:8000/config
- Frontend: http://localhost:8501

Lưu ý: khi chạy local, nên bind bằng `localhost` để Streamlit hiện link đúng là `http://localhost:8501`.

## API Chính

- `GET /health`: kiểm tra hệ thống có đang chạy hay không.
- `GET /config`: xem cấu hình hiện tại.
- `POST /run-agent`: chạy toàn bộ workflow agent.

Ví dụ request:

```json
{
  "customer_id": "C001",
  "message": "My transfer failed 20 minutes ago and money was debited from my account"
}
```

## Cấu Trúc Dịch Vụ

- `backend/`: API Gateway FastAPI, nhận request, điều phối workflow và trả JSON kết quả.
- `intent_service/`: gRPC service dự đoán intent bằng model fine-tune của bạn.
- `frontend/`: giao diện web Streamlit để nhập message và xem kết quả.
- `ollama`: service sinh phản hồi ngôn ngữ tự nhiên qua HTTP.
- `docker-compose.yml`: cấu hình chạy toàn bộ hệ thống.

## Ghi Chú

- Backend gọi Intent Service qua `INTENT_SERVICE_HOST` và `INTENT_SERVICE_PORT`.
- Ollama được khai báo trong `docker-compose.yml`.
- Nếu chạy local mà không có service gRPC, backend vẫn có cơ chế fallback.

## Kịch Bản Quay Video Demo

Bạn có thể quay video theo kịch bản ngắn sau:

1. Mở đầu 10-15 giây: giới thiệu tên đề tài, mục tiêu hệ thống và các service chính.
2. Hiển thị terminal đã chạy `docker compose up --build` và nói rõ có 4 container: backend, intent-service, frontend, ollama.
3. Mở `http://localhost:8000/health` để chứng minh backend đang chạy.
4. Mở `http://localhost:8000/config` để cho thấy cấu hình hệ thống.
5. Mở `http://localhost:8501` và nhập yêu cầu mẫu 1:

```text
My transfer failed 20 minutes ago and money was debited from my account
```

6. Trình bày kết quả trả về: intent, priority, draft phản hồi, missing information, action.
7. Chạy thêm yêu cầu mẫu 2 để demo tình huống khác:

```text
My account is blocked and I cannot login to my banking app
```

8. Nêu ngắn gọn rằng intent-service đang dùng model fine-tune của bạn và backend chỉ gọi qua gRPC.
9. Kết thúc bằng một câu tóm tắt: hệ thống đã được container hóa và chạy được end-to-end.