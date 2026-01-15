# Todo App - Full-Stack Application (Hackathon Phase II)

A modern Todo application built with Next.js 14, FastAPI, and Neon PostgreSQL. Built using V0 by Vercel for frontend and Claude Code for backend.


## 📁 Project Structure

hackathon-todo/
├── frontend/ # Next.js 14 app (V0-generated)
│ ├── app/ # App Router pages
│ ├── components/ui/ # UI components (V0)
│ │ ├── add-todo-form.tsx
│ │ ├── todo-list.tsx
│ │ ├── todo-item.tsx
│ │ └── dashboard-header.tsx
│ └── lib/api.ts # API client
├── backend/ # FastAPI server
│ ├── main.py # FastAPI app
│ ├── models.py # SQLModel models
│ └── routes/tasks.py # Task API routes
└── specs/ # Spec-Kit specifications
text


## ✨ Features
- ✅ **Task Management** - Add, edit, delete, mark complete
- ✅ **User Authentication** - JWT with Better Auth
- ✅ **Real-time Updates** - Auto-refresh task list
- ✅ **Responsive Design** - Mobile-first UI (V0-generated)
- ✅ **Modern UI** - Tailwind CSS + shadcn components

## 🛠️ Tech Stack
### Frontend (V0 by Vercel)
- **Framework:** Next.js 14 (App Router)
- **Language:** TypeScript
- **Styling:** Tailwind CSS
- **UI Components:** shadcn/ui
- **Authentication:** Better Auth

### Backend (Claude Code)
- **Framework:** FastAPI (Python)
- **ORM:** SQLModel
- **Database:** Neon PostgreSQL (Serverless)
- **Authentication:** JWT tokens

## 🚀 Getting Started

### Prerequisites
- Node.js 18+ 
- Python 3.11+
- Git

### Installation
1. **Clone repository:**
   ```bash
   git clone https://github.com/Mehreen676/Hackathon_02_phase_02_fullstack_ToDoApp.git
   cd Hackathon_02_phase_02_fullstack_ToDoApp

Frontend setup:
bash

cd frontend
npm install
cp .env.local.example .env.local
# Add environment variables
npm run dev

Backend setup:
bash

cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Add environment variables
uvicorn main:app --reload

    Open browser:

        Frontend: http://localhost:3000

        Backend API: http://localhost:8000

        API Docs: http://localhost:8000/docs


🔧 Environment Variables
Frontend (.env.local)
env

NEXT_PUBLIC_API_URL=http://localhost:8000
BETTER_AUTH_SECRET=your_secret_key

Backend (.env)
env

DATABASE_URL=your_neon_postgres_url
SECRET_KEY=your_jwt_secret

📚 API Documentation
Task Endpoints

    GET /api/tasks - List all tasks

    POST /api/tasks - Create new task

    PUT /api/tasks/{id} - Update task

    DELETE /api/tasks/{id} - Delete task

    PATCH /api/tasks/{id}/complete - Mark complete

🎯 Hackathon Progress

    Phase I: Python console app

    Phase II: Full-stack web app (Current)

    Phase III: AI Chatbot

    Phase IV: Kubernetes deployment

    Phase V: Cloud deployment with Kafka

📄 License

MIT License
👥 Contributors

    Mehreen Asghar Ali

Built for Hackathon II - Spec-Driven Development
text