# Database Setup Guide

## Critical Blocker: Python Dependencies

**Issue**: `psycopg[binary]==3.1.18` fails to install on Windows due to missing Rust compiler.

### Solution Options:

#### Option 1: Use Pre-built Wheels (Recommended)
```bash
# Remove psycopg, use psycopg-binary instead
pip install psycopg-binary==3.1.18
```

#### Option 2: Install PostgreSQL Development Tools
1. Download PostgreSQL for Windows
2. Install with development libraries
3. Add `pg_config` to PATH
4. Retry: `pip install -r requirements.txt`

#### Option 3: Use Docker
```bash
# Use Docker container with all dependencies pre-installed
docker-compose up -d
```

## Neon PostgreSQL Provisioning

### Step 1: Create Neon Project

1. Go to https://neon.tech
2. Sign up/log in
3. Click "Create Project"
4. Note the connection string format:
   ```
   postgresql://user:password@host/database?sslmode=require
   ```

### Step 2: Update `.env` File

Update `backend/.env` with actual connection string:

```env
DATABASE_URL=postgresql://user:password@ep-xxx.region.aws.neon.tech/neondb?sslmode=require
JWT_SECRET=<generate-secure-secret-here>
```

**Generate JWT Secret**:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### Step 3: Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### Step 4: Run Migrations

```bash
# Apply database migrations
alembic upgrade head
```

### Step 5: Verify Connection

```bash
# Test database connection
python -c "from app.database import engine; print('Connected!' if engine else 'Failed')"
```

## Database Schema

The migration `001_create_tasks_table.py` creates:

### Users Table
- `id` (UUID, primary key)
- `email` (string, unique, indexed)
- `password_hash` (string, bcrypt hashed)
- `name` (string, optional)
- `created_at` (timestamp)

### Tasks Table
- `id` (UUID, primary key)
- `user_id` (UUID, foreign key to users)
- `title` (string, max 255 chars)
- `description` (string, max 2000 chars, optional)
- `status` (enum: incomplete/completed)
- `priority` (enum: low/medium/high, optional)
- `due_date` (timestamp, optional)
- `created_at` (timestamp)
- `updated_at` (timestamp)

### Indexes
- `ix_users_email` - Unique index on email
- `ix_tasks_user_id` - Index for user isolation queries
- `ix_tasks_status` - Index for status filtering
- `ix_tasks_priority` - Index for priority filtering
- `ix_tasks_user_status` - Compound index for user + status queries

## Testing Database Connection

```python
# backend/test_db.py
from app.database import engine
from sqlmodel import Session, select
from app.models.user import User

# Test connection
with Session(engine) as session:
    users = session.exec(select(User)).all()
    print(f"Found {len(users)} users")
```

## Current Status

- ✅ Database models defined (`backend/app/models/`)
- ✅ Migration created (`backend/alembic/versions/001_create_tasks_table.py`)
- ✅ Database connection code ready (`backend/app/database.py`)
- ❌ **Dependencies not installed** (blocker)
- ❌ **No Neon database provisioned**
- ❌ **Migration not applied**

## Next Steps (When Dependencies Resolve)

1. Provision Neon database
2. Update `.env` with real connection string
3. Run `alembic upgrade head`
4. Test with signup endpoint: `POST /api/auth/signup`
5. Verify user isolation with task operations
