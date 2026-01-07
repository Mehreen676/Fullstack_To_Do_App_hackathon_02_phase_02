---
id: 002
title: Create Full-Stack Todo CRUD Plan
stage: plan
date: 2026-01-06
surface: agent
model: claude-sonnet-4-5
feature: fullstack-todo-crud
branch: 001-fullstack-todo-crud
user: system
command: /sp.plan
labels: ["planning", "architecture", "phase-ii", "fullstack", "todo-crud"]
links:
  spec: specs/001-fullstack-todo-crud/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-fullstack-todo-crud/plan.md
tests:
  - Constitution check validation (all 6 principles passed)
  - Security requirements verification
---

## Prompt

**Context**: User executed `/sp.plan` command after completing feature specification. Following spec-driven development workflow per constitution, SYSTEM PLANNER agent generates implementation plan.

**Agent**: SYSTEM PLANNER

**Prerequisites**:
- Feature specification exists and validated (spec.md)
- Constitution ratified (v1.0.0)
- Branch created (001-fullstack-todo-crud)

**Command executed**: `/sp.plan`

## Response snapshot

**[SYSTEM PLANNER]** Implementation plan created successfully for Full-Stack Todo CRUD Web Application.

### Plan Highlights:

**Summary**: Multi-user todo task management with CRUD operations using Next.js 16+, FastAPI, SQLModel, and Neon PostgreSQL with Better Auth JWT-based authentication.

**Technical Stack Defined**:
- Frontend: TypeScript, Next.js 16 (App Router), Tailwind CSS 3.4, Better Auth
- Backend: Python 3.11, FastAPI 0.109, SQLModel 0.0.14, python-jose (JWT)
- Database: Neon Serverless PostgreSQL with Alembic migrations
- Testing: pytest + Jest, integration tests, user isolation tests

**Performance Goals**:
- Task creation: < 5 seconds end-to-end
- Task list view: < 2 seconds load time
- API latency: < 200ms p95
- Support: 100+ concurrent users

**Constitution Check**: ✅ ALL 6 PRINCIPLES PASSED
1. ✅ Spec-First Development - spec.md exists and complete
2. ✅ Specs as Single Source of Truth - all decisions documented
3. ✅ Mandatory Markdown Specifications - Feature spec complete, API/DB/UI specs planned
4. ✅ Stop on Unclear Specs - Zero [NEEDS CLARIFICATION] markers
5. ✅ Code Must Follow Specs - Task ID enforcement planned
6. ✅ Phase-Aware Development - Only Phase II features included

**Security Requirements Verified**:
- ✅ JWT mandatory on all protected endpoints
- ✅ user_id extraction from verified JWT only
- ✅ Never trust frontend user_id
- ✅ Database queries: WHERE user_id = jwt.user_id
- ✅ 401/403 error handling defined
- ✅ Shared JWT secret via environment variables

**Project Structure**:
- Backend: 13 files to create (FastAPI app, models, routers, tests)
- Frontend: 15 files to create (Next.js pages, components, lib)
- Documentation: 4 files to create (research, data-model, contracts, quickstart)

**Phase 0 Research Tasks** (5 identified):
1. Better Auth + JWT integration pattern
2. FastAPI JWT verification middleware
3. SQLModel with Neon PostgreSQL connection
4. Next.js App Router data fetching strategy
5. User isolation testing strategy

**Phase 1 Design Artifacts**:
1. data-model.md - Task entity schema with indexes and constraints
2. contracts/openapi.yaml - 9 API endpoints (3 auth, 6 task CRUD)
3. quickstart.md - Developer setup guide
4. Agent context update - Add Phase II technologies

**API Endpoints Designed** (6 task CRUD + 3 auth):
- POST /api/tasks - Create task
- GET /api/tasks - List user's tasks (with filters)
- GET /api/tasks/{id} - Get single task
- PUT /api/tasks/{id} - Update task
- PATCH /api/tasks/{id}/status - Toggle completion
- DELETE /api/tasks/{id} - Delete task

**Data Model**:
- Task entity: 9 fields (id, user_id, title, description, status, priority, due_date, created_at, updated_at)
- 5 indexes for query optimization
- 5 constraints for data integrity
- User 1:N Task relationship

**Frontend Pages**:
1. app/page.tsx - Landing/home (Server Component)
2. app/tasks/page.tsx - Task list dashboard (Server Component + Client filters)
3. app/tasks/new/page.tsx - Create task form (Client Component)
4. app/tasks/[id]/page.tsx - Task detail/edit (mixed)

**Component Library** (10-15 components):
- UI: Button, Input, Card, Modal
- Tasks: TaskList, TaskCard, TaskForm, TaskFilters, EmptyState
- Layout: Header, Navigation, Footer

### Reasoning Applied:

**Architecture Decision**: Monorepo structure with frontend/ and backend/ separation per constitution requirement for folder boundaries.

**Security-First Design**: All endpoints validate JWT, all queries filter by user_id, no cross-user access possible by design.

**Technology Validation**: Identified 5 research tasks to validate integration patterns before implementation (Better Auth + FastAPI JWT flow, SQLModel + Neon connection, etc.).

**Performance Planning**: Set measurable targets (< 5s task creation, < 2s page load) aligned with spec success criteria.

**Phase Compliance**: Excluded AI/RAG (Phase IV) and chatbot (Phase V) features per constitution Phase II boundaries.

## Outcome

- ✅ Impact: Complete implementation plan ready for task breakdown
- 🧪 Tests: Constitution gate passed (6/6 principles), security requirements verified
- 📁 Files: 1 file created (plan.md with detailed architecture)
- 🔁 Next prompts: `/sp.tasks` to generate task breakdown with IDs (T-101, T-102...), then implementation
- 🧠 Reflection: Plan demonstrates systematic architecture with constitution compliance, security-first design, and clear separation between planning (no code) and implementation (next phase). File manifest provides complete blueprint for 32 files across backend, frontend, and docs.

## Evaluation notes (flywheel)

- Failure modes observed: None. Plan follows spec requirements precisely with constitution validation gates.
- Graders run and results (PASS/FAIL): **PASS** - All 6 constitution principles validated, security requirements verified
- Prompt variant (if applicable): Multi-agent planning with explicit SYSTEM PLANNER delegation
- Next experiment (smallest change to try): Proceed to `/sp.tasks` to generate granular task breakdown with task IDs following plan structure
