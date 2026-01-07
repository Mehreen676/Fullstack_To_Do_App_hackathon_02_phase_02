# Implementation Plan: Full-Stack Todo CRUD Web Application

**Branch**: `001-fullstack-todo-crud` | **Date**: 2026-01-06 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-fullstack-todo-crud/spec.md`

## Summary

Build a multi-user todo task management web application with full CRUD operations (Create, Read, Update, Delete). The application will use Next.js 16+ for the frontend, FastAPI for the backend, SQLModel for ORM, and Neon PostgreSQL for data persistence. Authentication will be handled via Better Auth with JWT tokens, ensuring strict user isolation where users can only access their own tasks. The system will support basic task attributes (title, description, status, priority, due date) with responsive UI for mobile and desktop browsers.

## Technical Context

**Language/Version**:
- Frontend: TypeScript (ES2022+) with Next.js 16+
- Backend: Python 3.11+

**Primary Dependencies**:
- Frontend: Next.js 16+ (App Router), React 18+, Tailwind CSS 3.4+, Better Auth
- Backend: FastAPI 0.109+, SQLModel 0.0.14+, Pydantic 2.5+, python-jose (JWT), passlib
- Database Driver: psycopg2-binary or asyncpg
- Deployment: Vercel (frontend), Railway/Render (backend), Neon (PostgreSQL)

**Storage**:
- Database: Neon Serverless PostgreSQL (production)
- Local Development: PostgreSQL 15+ or Neon development branch
- Schema Management: SQLModel migrations via Alembic

**Testing**:
- Frontend: Jest + React Testing Library, Playwright (E2E)
- Backend: pytest + pytest-asyncio, httpx (API testing)
- Integration: End-to-end tests covering frontend → API → database

**Target Platform**:
- Frontend: Modern browsers (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+)
- Backend: Linux server (Docker containerized)
- Mobile: Responsive web (no native apps)

**Project Type**: Web application (monorepo with frontend/ and backend/ separation)

**Performance Goals**:
- Task creation: < 5 seconds end-to-end (UI interaction → database → UI update)
- Task list view: < 2 seconds page load time
- Task updates/deletes: < 1 second response time
- API endpoints: < 200ms p95 latency
- Support 100+ concurrent users without degradation

**Constraints**:
- User isolation: 100% enforcement - no cross-user data access permitted
- JWT validation: Mandatory on all protected endpoints
- Database queries: MUST filter by authenticated user_id
- No inline styles: Tailwind CSS only
- Phase II scope: No AI/RAG features, no chatbot interface

**Scale/Scope**:
- Expected users: 100-1000 concurrent users
- Tasks per user: Support up to 1000 tasks efficiently
- API endpoints: ~8-10 CRUD endpoints
- Frontend pages: 3-5 pages (dashboard, task list, task detail/edit)
- Frontend components: 10-15 reusable components

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### ✅ Principle I: Spec-First Development
- **Status**: PASS
- **Evidence**: Feature specification exists at `specs/001-fullstack-todo-crud/spec.md` with complete user stories, functional requirements, and success criteria
- **Next**: Planning phase initiated per constitution workflow

### ✅ Principle II: Specs as Single Source of Truth
- **Status**: PASS
- **Evidence**: All architectural decisions documented in spec.md (auth strategy, user isolation, tech stack in assumptions)
- **Verification**: This plan derives directly from spec requirements (FR-001 through FR-025)

### ✅ Principle III: Mandatory Markdown Specifications
- **Status**: PASS - Feature Spec complete
- **Required Next**:
  - API Spec: Will be generated in Phase 1 (contracts/)
  - Database Spec: Will be generated in Phase 1 (data-model.md)
  - UI Spec: Will be generated in Phase 1 (design decisions in plan)

### ✅ Principle IV: Stop on Unclear Specs
- **Status**: PASS
- **Evidence**: Spec validation checklist passed with zero [NEEDS CLARIFICATION] markers
- **Confirmation**: All ambiguities resolved with documented assumptions

### ✅ Principle V: Code Must Follow Specs
- **Status**: DEFERRED to Implementation Phase
- **Plan**: All implementation tasks will reference task IDs from tasks.md (generated in Phase 2)
- **Enforcement**: Review & Compliance Agent will audit post-implementation

### ✅ Principle VI: Phase-Aware Development
- **Status**: PASS
- **Verification**: Feature includes only Phase II allowed features:
  - ✅ Task CRUD operations
  - ✅ Multi-user support with user isolation
  - ✅ JWT-based authentication
  - ✅ Next.js responsive UI
  - ✅ FastAPI REST API
  - ✅ Neon PostgreSQL
- **Exclusions**: No AI/RAG (Phase IV), no chatbot (Phase V)

### Security & Authentication Requirements

**From Constitution Section "Security & Authentication Standards":**

✅ **JWT Mandatory**: All protected endpoints will validate JWT tokens
✅ **User Extraction**: user_id extracted from verified JWT payload only
✅ **Never Trust Frontend**: Backend will never trust user_id from request body/query params
✅ **401 Unauthorized**: Implemented for missing/invalid tokens
✅ **403 Forbidden**: Implemented for cross-user access attempts
✅ **Database Filtering**: All queries: `WHERE user_id = jwt.user_id`
✅ **URL Validation**: Routes like `/api/users/{user_id}/tasks` will validate `url_user_id == jwt.user_id`
✅ **Shared JWT Secret**: Environment variable `.env` for both frontend and backend

**GATE RESULT**: ✅ ALL CHECKS PASSED - Proceed to Phase 0

## Project Structure

### Documentation (this feature)

```text
specs/001-fullstack-todo-crud/
├── spec.md              # Feature specification (completed via /sp.specify)
├── plan.md              # This file (completed via /sp.plan)
├── research.md          # Phase 0 output (technology validation)
├── data-model.md        # Phase 1 output (database schema design)
├── quickstart.md        # Phase 1 output (developer setup guide)
├── contracts/           # Phase 1 output (API contracts)
│   └── openapi.yaml     # OpenAPI 3.1 specification
├── checklists/          # Quality validation
│   └── requirements.md  # Spec quality checklist (completed)
└── tasks.md             # Phase 2 output (NOT created by /sp.plan)
```

### Source Code (repository root)

```text
# Web application structure (frontend + backend)

backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration (environment variables, JWT secret)
│   ├── database.py          # Database connection and session management
│   ├── dependencies.py      # Dependency injection (get_db, get_current_user)
│   ├── models/              # SQLModel database models
│   │   ├── __init__.py
│   │   ├── user.py          # User model (from auth system)
│   │   └── task.py          # Task model
│   ├── schemas/             # Pydantic request/response schemas
│   │   ├── __init__.py
│   │   ├── task.py          # TaskCreate, TaskUpdate, TaskResponse
│   │   └── auth.py          # Token schema
│   ├── routers/             # API route handlers
│   │   ├── __init__.py
│   │   ├── auth.py          # JWT verification middleware
│   │   └── tasks.py         # Task CRUD endpoints
│   ├── services/            # Business logic layer
│   │   ├── __init__.py
│   │   └── task_service.py  # Task CRUD operations
│   └── middleware/          # Custom middleware
│       ├── __init__.py
│       └── jwt_middleware.py # JWT validation
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # pytest fixtures
│   ├── test_auth.py         # Authentication tests
│   ├── test_tasks.py        # Task CRUD tests
│   └── test_user_isolation.py # User isolation security tests
├── alembic/                 # Database migrations
│   ├── versions/
│   └── env.py
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variables template
└── README.md                # Backend setup instructions

frontend/
├── app/                     # Next.js App Router
│   ├── layout.tsx           # Root layout
│   ├── page.tsx             # Home/landing page
│   ├── tasks/               # Task pages
│   │   ├── page.tsx         # Task list page (Server Component)
│   │   ├── [id]/            # Dynamic task detail route
│   │   │   └── page.tsx     # Task detail/edit page
│   │   └── new/             # New task creation
│   │       └── page.tsx     # New task form page
│   └── api/                 # API route handlers (if needed for auth)
│       └── auth/
│           └── [...nextauth].ts
├── components/              # React components
│   ├── ui/                  # Reusable UI components
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   ├── Card.tsx
│   │   └── Modal.tsx
│   ├── tasks/               # Task-specific components
│   │   ├── TaskList.tsx     # Task list display
│   │   ├── TaskCard.tsx     # Individual task card
│   │   ├── TaskForm.tsx     # Task create/edit form (Client Component)
│   │   ├── TaskFilters.tsx  # Priority/status filters (Client Component)
│   │   └── EmptyState.tsx   # Empty task list message
│   └── layout/              # Layout components
│       ├── Header.tsx
│       ├── Navigation.tsx
│       └── Footer.tsx
├── lib/                     # Shared utilities
│   ├── api.ts               # Centralized API client (fetch wrapper with JWT)
│   ├── auth.ts              # Better Auth configuration
│   ├── types.ts             # TypeScript types/interfaces
│   └── utils.ts             # Helper functions
├── public/                  # Static assets
│   └── images/
├── styles/                  # Global styles (if needed beyond Tailwind)
│   └── globals.css
├── .env.local.example       # Environment variables template
├── next.config.js           # Next.js configuration
├── tailwind.config.js       # Tailwind CSS configuration
├── tsconfig.json            # TypeScript configuration
├── package.json             # Dependencies
└── README.md                # Frontend setup instructions

# Root level
.gitignore
README.md                    # Project overview and setup
docker-compose.yml           # Local development environment (optional)
.env.example                 # Shared environment variables template
```

## Phase 0: Research & Technology Validation

**Objective**: Resolve any technical unknowns and validate technology choices against requirements.

### Research Tasks

1. **Better Auth + JWT Integration Pattern**
   - **Question**: How to configure Better Auth in Next.js to issue JWT tokens consumable by FastAPI?
   - **Research**: Better Auth JWT provider configuration, shared secret setup
   - **Output**: JWT issuance flow, token structure, validation approach

2. **FastAPI JWT Verification Middleware**
   - **Question**: Best practice for JWT validation in FastAPI with user_id extraction?
   - **Research**: python-jose vs PyJWT, dependency injection patterns for get_current_user
   - **Output**: Middleware implementation pattern, error handling (401/403)

3. **SQLModel with Neon PostgreSQL**
   - **Question**: Connection string format, async vs sync engine, migration strategy?
   - **Research**: Neon connection pooling, SQLModel async support, Alembic integration
   - **Output**: Database connection pattern, migration workflow

4. **Next.js App Router Data Fetching**
   - **Question**: Server Components vs Client Components for task list rendering?
   - **Research**: When to use server-side data fetching vs client-side with SWR/React Query
   - **Output**: Data fetching strategy per page

5. **User Isolation Testing Strategy**
   - **Question**: How to test that user A cannot access user B's tasks?
   - **Research**: pytest fixtures for multi-user scenarios, integration test patterns
   - **Output**: Test harness design for security validation

### Technology Decisions (from Spec Assumptions)

**Frontend Stack:**
- **Framework**: Next.js 16+ (App Router) - Rationale: Modern React, SSR/SSG support, excellent DX
- **Styling**: Tailwind CSS 3.4+ - Rationale: Utility-first, responsive design, no inline styles per constitution
- **Auth**: Better Auth - Rationale: JWT support, Next.js integration, customizable

**Backend Stack:**
- **Framework**: FastAPI - Rationale: High performance, async support, automatic OpenAPI docs
- **ORM**: SQLModel - Rationale: Pydantic integration, type safety, similar to SQLAlchemy
- **Database**: Neon Serverless PostgreSQL - Rationale: Serverless scaling, connection pooling, cost-effective

**Authentication Approach:**
- **Method**: JWT tokens in Authorization header
- **Flow**: Better Auth (frontend) issues JWT → FastAPI validates → Extracts user_id
- **Security**: Shared JWT secret via environment variables

### Alternatives Considered

| Decision | Chosen | Alternative | Rationale |
|----------|--------|-------------|-----------|
| Frontend Framework | Next.js | Remix, SvelteKit | Better ecosystem, Vercel deployment, team familiarity |
| Backend Framework | FastAPI | Django REST, Flask | Async support, performance, automatic API docs |
| ORM | SQLModel | SQLAlchemy, Prisma | Type safety, Pydantic integration |
| Database | Neon PostgreSQL | Supabase, PlanetScale | PostgreSQL compatibility, serverless scaling |
| Auth Provider | Better Auth | NextAuth, Clerk | JWT support, open-source, customizable |

**Output**: `research.md` documenting all findings and final decisions

## Phase 1: Design & Contracts

**Prerequisites**: research.md complete with all technology decisions validated

### 1. Data Model Design (`data-model.md`)

**Entities** (extracted from spec FR-011 through FR-018):

#### Task Entity

```
Task:
  - id: UUID (primary key, auto-generated)
  - user_id: UUID (foreign key to User, indexed, NOT NULL)
  - title: String (1-500 characters, NOT NULL)
  - description: Text (0-2000 characters, nullable)
  - status: Enum["incomplete", "completed"] (default: "incomplete")
  - priority: Enum["low", "medium", "high"] (default: "medium", nullable)
  - due_date: DateTime (ISO 8601, nullable)
  - created_at: DateTime (auto-generated, NOT NULL)
  - updated_at: DateTime (auto-updated, NOT NULL)

Indexes:
  - Primary: id
  - Foreign Key: user_id (references users.id)
  - Composite: (user_id, created_at) for efficient user task queries
  - Composite: (user_id, status) for filtering by status
  - Composite: (user_id, priority) for filtering by priority

Constraints:
  - title length: CHECK(length(title) >= 1 AND length(title) <= 500)
  - description length: CHECK(description IS NULL OR length(description) <= 2000)
  - user_id: NOT NULL, CASCADE DELETE (if user deleted, tasks deleted)
  - status: CHECK(status IN ('incomplete', 'completed'))
  - priority: CHECK(priority IS NULL OR priority IN ('low', 'medium', 'high'))
```

#### User Entity (Referenced)

```
User:
  - id: UUID (primary key, managed by Better Auth)
  - email: String (unique, NOT NULL, managed by auth system)
  - name: String (nullable, managed by auth system)
  - created_at: DateTime (managed by auth system)

Note: User table managed by Better Auth. Backend only references user_id.
```

**Relationships:**
- User 1:N Task (one user has many tasks)
- Task ownership enforced via foreign key and application-level filtering

### 2. API Contract Design (`contracts/openapi.yaml`)

**From Functional Requirements FR-001 through FR-010:**

#### Endpoints

**Authentication:**
- `POST /api/auth/login` - Issue JWT token (handled by Better Auth)
- `POST /api/auth/refresh` - Refresh JWT token (handled by Better Auth)
- `POST /api/auth/logout` - Invalidate session (handled by Better Auth)

**Task CRUD (all require JWT):**
- `POST /api/tasks` - Create new task (FR-001)
  - Request: `{ title: string, description?: string, priority?: "low"|"medium"|"high", due_date?: string }`
  - Response: `{ id: uuid, user_id: uuid, title: string, ... }` (201 Created)
  - Errors: 400 (validation), 401 (no auth), 422 (invalid data)

- `GET /api/tasks` - List user's tasks (FR-002)
  - Query params: `?status=incomplete|completed&priority=low|medium|high&sort=created_at|priority|due_date`
  - Response: `{ tasks: [...], total: number }` (200 OK)
  - Errors: 401 (no auth)

- `GET /api/tasks/{task_id}` - Get single task (FR-002)
  - Response: `{ id: uuid, user_id: uuid, title: string, ... }` (200 OK)
  - Errors: 401 (no auth), 403 (not owner), 404 (not found)

- `PUT /api/tasks/{task_id}` - Update task (FR-003)
  - Request: `{ title?: string, description?: string, status?: string, priority?: string, due_date?: string }`
  - Response: `{ id: uuid, ... }` (200 OK)
  - Errors: 400 (validation), 401 (no auth), 403 (not owner), 404 (not found)

- `PATCH /api/tasks/{task_id}/status` - Toggle completion (FR-003)
  - Request: `{ completed: boolean }`
  - Response: `{ id: uuid, status: string }` (200 OK)
  - Errors: 401 (no auth), 403 (not owner), 404 (not found)

- `DELETE /api/tasks/{task_id}` - Delete task (FR-004)
  - Response: 204 No Content
  - Errors: 401 (no auth), 403 (not owner), 404 (not found)

**Error Response Format:**
```json
{
  "detail": "Error message",
  "code": "ERROR_CODE",
  "timestamp": "2026-01-06T12:00:00Z"
}
```

### 3. Frontend Page Design

**Pages** (Server Components by default):

1. **`app/page.tsx`** - Landing/Home
   - Server Component
   - Redirect to `/tasks` if authenticated
   - Show login/signup if not authenticated

2. **`app/tasks/page.tsx`** - Task List Dashboard
   - Server Component (fetch tasks server-side)
   - Display task list with filters
   - Client Component for filters/interactions (TaskFilters.tsx)

3. **`app/tasks/new/page.tsx`** - Create New Task
   - Client Component (form with state)
   - TaskForm component

4. **`app/tasks/[id]/page.tsx`** - Task Detail/Edit
   - Server Component (fetch task data)
   - Client Component for edit form

**Components** (UI Library):
- Button, Input, Card, Modal (reusable UI)
- TaskCard, TaskForm, TaskFilters (task-specific)
- Header, Navigation (layout)

### 4. Developer Quickstart (`quickstart.md`)

**Setup Steps:**
1. Clone repository
2. Install dependencies (backend: pip, frontend: npm)
3. Configure environment variables (.env files)
4. Set up database (Neon connection string or local PostgreSQL)
5. Run migrations (Alembic)
6. Start development servers (FastAPI + Next.js)
7. Access application (http://localhost:3000)

### 5. Agent Context Update

Run: `.specify/scripts/powershell/update-agent-context.ps1 -AgentType claude`

**Technologies to add**:
- Next.js 16 (App Router)
- FastAPI
- SQLModel
- Neon PostgreSQL
- Better Auth
- Tailwind CSS

**Output**: Updated `.claude/` or `CLAUDE.md` with Phase II context

---

## Constitution Re-Check (Post-Design)

### ✅ Principle III: Mandatory Markdown Specifications
- **Status**: PASS
- **Evidence**:
  - ✅ Feature Spec: `spec.md` (completed)
  - ✅ API Spec: `contracts/openapi.yaml` (will be generated in Phase 1)
  - ✅ Database Spec: `data-model.md` (will be generated in Phase 1)
  - ✅ UI Spec: Design decisions documented in this plan

### ✅ Security & User Isolation Enforcement
- **Status**: VERIFIED in design
- **Evidence**:
  - All API endpoints check JWT (via dependency injection)
  - Database queries filter by `user_id = jwt.user_id`
  - No endpoint accepts user_id from request body
  - 403 errors for cross-user access attempts
  - Integration tests will validate isolation

**GATE RESULT**: ✅ ALL CHECKS PASSED - Ready for Phase 2 (/sp.tasks)

---

## Next Steps

1. **Run `/sp.tasks`** to generate task breakdown with IDs (T-101, T-102, ...)
2. **Phase 0 Implementation**: Execute research tasks, document findings in `research.md`
3. **Phase 1 Implementation**: Generate `data-model.md`, `contracts/openapi.yaml`, `quickstart.md`
4. **Phase 2 Implementation**: Execute tasks referencing task IDs
5. **Review**: Compliance Agent audits implementation against specs

---

## Appendix: File Manifest (Files to Create/Modify)

### To Create (Backend):
- `backend/app/main.py`
- `backend/app/config.py`
- `backend/app/database.py`
- `backend/app/dependencies.py`
- `backend/app/models/task.py`
- `backend/app/schemas/task.py`
- `backend/app/routers/tasks.py`
- `backend/app/services/task_service.py`
- `backend/app/middleware/jwt_middleware.py`
- `backend/tests/test_tasks.py`
- `backend/tests/test_user_isolation.py`
- `backend/requirements.txt`
- `backend/.env.example`

### To Create (Frontend):
- `frontend/app/layout.tsx`
- `frontend/app/page.tsx`
- `frontend/app/tasks/page.tsx`
- `frontend/app/tasks/new/page.tsx`
- `frontend/app/tasks/[id]/page.tsx`
- `frontend/components/tasks/TaskList.tsx`
- `frontend/components/tasks/TaskCard.tsx`
- `frontend/components/tasks/TaskForm.tsx`
- `frontend/components/tasks/TaskFilters.tsx`
- `frontend/components/tasks/EmptyState.tsx`
- `frontend/components/ui/Button.tsx`
- `frontend/components/ui/Input.tsx`
- `frontend/lib/api.ts`
- `frontend/lib/auth.ts`
- `frontend/lib/types.ts`
- `frontend/.env.local.example`
- `frontend/tailwind.config.js`

### To Create (Documentation):
- `specs/001-fullstack-todo-crud/research.md`
- `specs/001-fullstack-todo-crud/data-model.md`
- `specs/001-fullstack-todo-crud/contracts/openapi.yaml`
- `specs/001-fullstack-todo-crud/quickstart.md`

### To Modify:
- None (all new files for Phase II)

---

**Plan Status**: ✅ COMPLETE - Ready for task generation via `/sp.tasks`
