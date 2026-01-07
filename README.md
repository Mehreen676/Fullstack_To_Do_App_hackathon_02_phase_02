# Todo App - Full-Stack CRUD Application

**Phase II: Full-Stack Web Application**

A multi-user todo task management application built with Next.js, FastAPI, and PostgreSQL.

## 🏗️ Architecture

```
ToDoApp/
├── frontend/          # Next.js 16 + TypeScript + Tailwind CSS
├── backend/           # FastAPI + SQLModel + PostgreSQL
└── specs/             # Feature specifications and planning docs
```

## 🚀 Features

- ✅ Create, Read, Update, Delete tasks
- ✅ Multi-user support with JWT authentication
- ✅ User isolation (users only see their own tasks)
- ✅ Responsive UI (mobile + desktop)
- ✅ Priority levels and task filtering
- ✅ Due date management

## 🛠️ Tech Stack

### Frontend
- **Framework**: Next.js 16 (App Router)
- **Language**: TypeScript
- **Styling**: Tailwind CSS
- **Auth**: Better Auth (JWT)

### Backend
- **Framework**: FastAPI
- **ORM**: SQLModel
- **Database**: Neon PostgreSQL
- **Auth**: JWT (python-jose)

## 📋 Prerequisites

- Node.js 18+
- Python 3.11+
- PostgreSQL 15+ (or Neon account)

## 🚀 Quick Start

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your DATABASE_URL and JWT_SECRET

# Run migrations
alembic upgrade head

# Start server
uvicorn app.main:app --reload
```

Backend will run at `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.local.example .env.local
# Edit .env.local with your API_URL

# Start development server
npm run dev
```

Frontend will run at `http://localhost:3000`

## 📖 Documentation

- [Feature Specification](specs/001-fullstack-todo-crud/spec.md)
- [Implementation Plan](specs/001-fullstack-todo-crud/plan.md)
- [Task Breakdown](specs/001-fullstack-todo-crud/tasks.md)
- [Constitution](. specify/memory/constitution.md)

## 🔒 Security

- JWT-based authentication
- User isolation enforced at database level
- Input sanitization (XSS prevention)
- CORS protection
- Environment variable management

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📦 Deployment

- **Frontend**: Vercel
- **Backend**: Railway / Render
- **Database**: Neon PostgreSQL

## 📄 License

MIT License

## 🤝 Contributing

This is a hackathon project following Spec-Driven Development principles.

---

**Built with ❤️ for Hackathon II: Evolution of Todo**
