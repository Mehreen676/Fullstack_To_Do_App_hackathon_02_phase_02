# Todo App Backend API

FastAPI backend with SQLModel ORM and PostgreSQL database.

## 🛠️ Tech Stack

- **Framework**: FastAPI 0.109+
- **ORM**: SQLModel 0.0.14+
- **Database**: PostgreSQL (Neon Serverless)
- **Auth**: JWT (python-jose)
- **Testing**: pytest

## 📁 Project Structure

```
backend/
├── app/
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Configuration management
│   ├── database.py          # Database connection
│   ├── dependencies.py      # Dependency injection
│   ├── models/              # SQLModel database models
│   ├── schemas/             # Pydantic request/response schemas
│   ├── routers/             # API route handlers
│   ├── services/            # Business logic layer
│   └── middleware/          # Custom middleware (JWT validation)
├── tests/                   # pytest test suite
├── alembic/                 # Database migrations
└── requirements.txt         # Python dependencies
```

## 🚀 Setup

### 1. Install Dependencies

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env`:
```env
DATABASE_URL=postgresql://user:pass@localhost:5432/todoapp
JWT_SECRET=your-secret-key-here
CORS_ORIGINS=http://localhost:3000
```

### 3. Run Migrations

```bash
alembic upgrade head
```

### 4. Start Server

```bash
uvicorn app.main:app --reload
```

API available at: `http://localhost:8000`
API docs: `http://localhost:8000/docs`

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/login` - User login (returns JWT)
- `POST /api/auth/refresh` - Refresh JWT token
- `POST /api/auth/logout` - Logout

### Tasks (all require JWT)
- `POST /api/tasks` - Create new task
- `GET /api/tasks` - List user's tasks (with filters)
- `GET /api/tasks/{id}` - Get single task
- `PUT /api/tasks/{id}` - Update task
- `PATCH /api/tasks/{id}/status` - Toggle completion
- `DELETE /api/tasks/{id}` - Delete task

## 🔒 Security

- All `/api/tasks` endpoints require valid JWT token
- User isolation: queries filtered by `user_id` from JWT
- 401 Unauthorized: missing/invalid token
- 403 Forbidden: cross-user access attempt

## 🧪 Testing

```bash
pytest
pytest --cov=app tests/  # With coverage
```

## 📦 Database Schema

### Tasks Table
```sql
CREATE TABLE tasks (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    title VARCHAR(500) NOT NULL,
    description TEXT,
    status VARCHAR(20) DEFAULT 'incomplete',
    priority VARCHAR(20),
    due_date TIMESTAMP,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX idx_tasks_user_created ON tasks(user_id, created_at);
CREATE INDEX idx_tasks_user_status ON tasks(user_id, status);
```

## 🐛 Debugging

Enable debug logging in `.env`:
```env
DEBUG=True
```

Check logs:
```bash
tail -f app.log
```

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLModel Documentation](https://sqlmodel.tiangodb.com/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)

---

**API Version**: 1.0.0
