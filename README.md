# DocuMind — Document OCR & AI Filing System

> Hệ thống hồ sơ số thông minh cho cá nhân và doanh nghiệp nhỏ.

## ✨ Tính Năng Chính

- 📄 **Upload & OCR** — Tải lên tài liệu, tự động OCR nhận dạng văn bản
- 🤖 **AI Extraction** — Trích xuất dữ liệu cấu trúc (hóa đơn, hợp đồng, bảo hành...)
- 🔍 **Smart Search** — Tìm kiếm full-text, fuzzy, và ngữ nghĩa
- 💬 **Chat AI** — Hỏi đáp với kho tài liệu, có nguồn chứng minh
- ⏰ **Reminders** — Nhắc việc tự động theo hạn (bảo hành, hợp đồng)
- 🔒 **Security** — ACL, RLS, audit log đầy đủ
- 📊 **Dashboard** — Tổng quan trạng thái, xử lý, review

## 🏗️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 15 (App Router) + Tailwind CSS v4 + shadcn/ui |
| Backend | FastAPI (Python 3.12+) |
| Database | PostgreSQL 16 + pgvector + pg_trgm |
| Storage | MinIO (S3-compatible) |
| Queue | Celery + Redis |
| OCR | OCRmyPDF + Tesseract + PaddleOCR |
| AI | OpenAI / Gemini / Ollama |

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 20+ (for frontend dev)
- Python 3.12+ (for backend dev)

### Setup

```bash
# 1. Clone & configure
cp .env.example .env
# Edit .env with your settings

# 2. Start all services
docker compose up -d

# 3. Run database migrations
docker compose exec api alembic upgrade head

# 4. Access
# Frontend: http://localhost:3000
# API Docs: http://localhost:8000/docs
# MinIO Console: http://localhost:9001
```

### Development (without Docker)

```bash
# Frontend
cd frontend
npm install
npm run dev

# Backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 📁 Project Structure

```
DocuMind/
├── frontend/          # Next.js 15 App Router
├── backend/           # FastAPI + Celery workers
├── .agents/           # AI agent skills & rules
├── docker-compose.yml # Service orchestration
├── .env.example       # Environment template
└── README.md
```

## 📖 Documentation

See [tailieu.md](./tailieu.md) for detailed architecture and design decisions.

## 📝 License

Private — All rights reserved.
