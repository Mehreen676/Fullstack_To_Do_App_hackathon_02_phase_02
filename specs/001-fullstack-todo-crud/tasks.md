# Tasks: Full-Stack Todo CRUD Web Application

**Input**: Design documents from `specs/001-fullstack-todo-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories)

**Tests**: Tests are OPTIONAL per constitution. Not generating test tasks unless explicitly requested.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/app/`, `frontend/app/`
- Paths below use web app structure per plan.md

---

## Phase 1: Project Setup & Infrastructure

**Goal**: Initialize monorepo structure, configure dependencies, and set up development environment.

**Tasks**:

- [ ] T001 [P] Create backend directory structure with app/, tests/, alembic/ folders
- [ ] T002 [P] Create frontend directory structure with app/, components/, lib/ folders
- [ ] T003 [P] Initialize backend/requirements.txt with FastAPI, SQLModel, python-jose, passlib, psycopg2-binary
- [ ] T004 [P] Initialize frontend/package.json with Next.js 16, React 18, Tailwind CSS, Better Auth
- [ ] T005 [P] Create backend/.env.example with DATABASE_URL, JWT_SECRET, CORS_ORIGINS placeholders
- [ ] T006 [P] Create frontend/.env.local.example with NEXT_PUBLIC_API_URL, JWT_SECRET placeholders
- [ ] T007 [P] Create .gitignore at project root for .env, node_modules/, __pycache__/, .next/
- [ ] T008 [P] Create backend/app/__init__.py (empty file for Python package)
- [ ] T009 [P] Create backend/app/models/__init__.py (empty file)
- [ ] T010 [P] Create backend/app/schemas/__init__.py (empty file)
- [ ] T011 [P] Create backend/app/routers/__init__.py (empty file)
- [ ] T012 [P] Create backend/app/services/__init__.py (empty file)
- [ ] T013 [P] Create backend/app/middleware/__init__.py (empty file)
- [ ] T014 [P] Create frontend/components/ui/ directory
- [ ] T015 [P] Create frontend/components/tasks/ directory
- [ ] T016 [P] Create frontend/components/layout/ directory
- [ ] T017 [P] Configure Tailwind CSS in frontend/tailwind.config.js with custom theme
- [ ] T018 [P] Create frontend/styles/globals.css with Tailwind directives
- [ ] T019 [P] Create README.md at project root with setup instructions and architecture overview
- [ ] T020 [P] Create backend/README.md with backend-specific setup and API documentation links

---

## Phase 2: Foundational Infrastructure (Blocking Prerequisites)

**Goal**: Set up core authentication, database connectivity, and shared infrastructure required by all user stories.

**Must Complete Before User Stories**: These are blocking dependencies.

### Database & Configuration

- [ ] T021 Create backend/app/config.py to load environment variables (DATABASE_URL, JWT_SECRET, CORS_ORIGINS)
- [ ] T022 Create backend/app/database.py with SQLModel engine, session maker, and get_db dependency
- [ ] T023 Initialize Alembic in backend/alembic/ with `alembic init` command
- [ ] T024 Configure backend/alembic/env.py to use SQLModel metadata for migrations

### Authentication & Security

- [ ] T025 Create backend/app/schemas/auth.py with TokenData, TokenResponse Pydantic models
- [ ] T026 Create backend/app/middleware/jwt_middleware.py with JWT token verification logic using python-jose
- [ ] T027 Create backend/app/dependencies.py with get_current_user dependency that extracts user_id from JWT
- [ ] T028 Create backend/app/models/user.py with User SQLModel (id, email, name, created_at) - references Better Auth schema
- [ ] T029 Configure Better Auth in frontend/lib/auth.ts with JWT provider and shared secret
- [ ] T030 Create frontend/lib/api.ts with fetch wrapper that automatically attaches JWT from Better Auth to Authorization header

### Backend API Foundation

- [ ] T031 Create backend/app/main.py with FastAPI app initialization, CORS middleware, and health check endpoint
- [ ] T032 Add JWT middleware to backend/app/main.py to validate tokens on all /api/ routes except login/signup
- [ ] T033 Create backend/app/routers/auth.py with placeholder routes for Better Auth integration (login, logout, refresh)

### Frontend Foundation

- [ ] T034 Create frontend/app/layout.tsx with root layout, HTML structure, and global styles import
- [ ] T035 Create frontend/app/page.tsx as landing page with redirect to /tasks if authenticated
- [ ] T036 Create frontend/lib/types.ts with TypeScript interfaces for Task (matching backend schema)
- [ ] T037 [P] Create frontend/components/ui/Button.tsx reusable component with Tailwind styling
- [ ] T038 [P] Create frontend/components/ui/Input.tsx reusable component with Tailwind styling
- [ ] T039 [P] Create frontend/components/ui/Card.tsx reusable component with Tailwind styling
- [ ] T040 [P] Create frontend/components/layout/Header.tsx with navigation and user info
- [ ] T041 [P] Create frontend/components/layout/Navigation.tsx with links to /tasks

---

## Phase 3: User Story 1 - Create New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create new todo tasks with title and optional description.

**Independent Test**: User can input task title/description, submit, and verify it appears in their task list.

**Acceptance Criteria**:
1. Logged-in user submits task "Buy groceries" → appears in task list
2. User submits task with title and description → both saved and displayed
3. User submits task without title → sees error "Title is required"

### Backend Implementation

- [ ] T042 [US1] Create backend/app/models/task.py with Task SQLModel (id, user_id, title, description, status, priority, due_date, created_at, updated_at) per FR-011 through FR-018
- [ ] T043 [US1] Create Alembic migration for tasks table in backend/alembic/versions/ with indexes on (user_id, created_at), (user_id, status), (user_id, priority)
- [ ] T044 [US1] Run Alembic migration to create tasks table in database
- [ ] T045 [US1] Create backend/app/schemas/task.py with TaskCreate (title, description?, priority?, due_date?) and TaskResponse Pydantic models
- [ ] T046 [US1] Create backend/app/services/task_service.py with create_task(db, task_data, user_id) function implementing FR-001 validation (title 1-500 chars, description max 2000 chars)
- [ ] T047 [US1] Create POST /api/tasks endpoint in backend/app/routers/tasks.py that calls task_service.create_task with authenticated user_id from JWT (FR-007, FR-008)
- [ ] T048 [US1] Add input sanitization to backend/app/services/task_service.py to prevent XSS attacks per FR-025
- [ ] T049 [US1] Add validation error responses (400) to POST /api/tasks for title validation failures per FR-023

### Frontend Implementation

- [ ] T050 [P] [US1] Create frontend/components/tasks/TaskForm.tsx as Client Component with title, description, priority, due_date fields and submit handler
- [ ] T051 [P] [US1] Create frontend/app/tasks/new/page.tsx with TaskForm component for creating new tasks
- [ ] T052 [US1] Implement form submission in TaskForm.tsx calling POST /api/tasks via frontend/lib/api.ts with JWT attachment
- [ ] T053 [US1] Add client-side validation to TaskForm.tsx for required title field (FR-023)
- [ ] T054 [US1] Add error message display in TaskForm.tsx for title validation errors per FR-019
- [ ] T055 [US1] Add success feedback in TaskForm.tsx (toast/notification) when task created per FR-020
- [ ] T056 [US1] Add redirect to /tasks after successful task creation in frontend/app/tasks/new/page.tsx

**Story Completion Checkpoint**: User can create tasks with title/description, see validation errors, and get confirmation feedback.

---

## Phase 4: User Story 2 - View Task List (Priority: P1) 🎯 MVP

**Goal**: Enable users to view all their tasks in a list.

**Independent Test**: User creates multiple tasks and verifies all appear in their list; user A sees only their tasks, not user B's.

**Acceptance Criteria**:
1. User with 3 tasks views task list → sees all 3 tasks
2. User A (5 tasks) sees only their tasks, not User B's (3 tasks) per FR-006
3. User with no tasks sees empty state message "No tasks yet. Create your first task!"

### Backend Implementation

- [ ] T057 [US2] Create GET /api/tasks endpoint in backend/app/routers/tasks.py with query params (?status, ?priority, ?sort) per plan.md API design
- [ ] T058 [US2] Implement backend/app/services/task_service.py list_tasks(db, user_id, status?, priority?, sort?) function with user isolation (WHERE user_id = jwt.user_id) per FR-006
- [ ] T059 [US2] Add pagination support to list_tasks service (limit=100, offset) for scalability per edge case handling
- [ ] T060 [US2] Add 403 Forbidden response to GET /api/tasks if user attempts to access with mismatched user_id per FR-010
- [ ] T061 [US2] Create GET /api/tasks/{task_id} endpoint in backend/app/routers/tasks.py for single task retrieval
- [ ] T062 [US2] Implement user ownership validation in GET /api/tasks/{task_id} - return 403 if task.user_id != jwt.user_id per FR-006

### Frontend Implementation

- [ ] T063 [P] [US2] Create frontend/components/tasks/TaskCard.tsx to display individual task (title, description, status, priority, due date)
- [ ] T064 [P] [US2] Create frontend/components/tasks/TaskList.tsx to render array of TaskCard components
- [ ] T065 [P] [US2] Create frontend/components/tasks/EmptyState.tsx with message "No tasks yet. Create your first task!" and button linking to /tasks/new
- [ ] T066 [US2] Create frontend/app/tasks/page.tsx as Server Component that fetches tasks from GET /api/tasks via server-side fetch
- [ ] T067 [US2] Implement client-side task list rendering in frontend/app/tasks/page.tsx with conditional EmptyState display per FR-022
- [ ] T068 [US2] Add responsive grid layout to TaskList.tsx using Tailwind CSS for mobile/desktop per FR-021
- [ ] T069 [US2] Add link from TaskCard to /tasks/{id} for task detail view

**Story Completion Checkpoint**: Users can view all their tasks in a responsive list with empty state handling. User isolation verified (users only see their own tasks).

---

## Phase 5: User Story 3 - Update Existing Tasks (Priority: P2)

**Goal**: Enable users to update task details (title, description, status) and mark tasks as complete/incomplete.

**Independent Test**: User creates task, modifies details, verifies changes persist.

**Acceptance Criteria**:
1. User edits task "Buy groceries" → "Buy groceries and milk" → title updates and saves
2. User marks incomplete task as complete → status changes to "completed" with visual distinction
3. User marks completed task as incomplete → status reverts to "incomplete"

### Backend Implementation

- [ ] T070 [US3] Create backend/app/schemas/task.py TaskUpdate model with optional fields (title?, description?, status?, priority?, due_date?)
- [ ] T071 [US3] Implement backend/app/services/task_service.py update_task(db, task_id, task_data, user_id) function with ownership validation per FR-003
- [ ] T072 [US3] Create PUT /api/tasks/{task_id} endpoint in backend/app/routers/tasks.py calling update_task service
- [ ] T073 [US3] Add validation to update_task service for title length (1-500 chars) and description length (max 2000 chars) per FR-024
- [ ] T074 [US3] Add 403 Forbidden response to PUT /api/tasks/{task_id} if task.user_id != jwt.user_id per FR-006
- [ ] T075 [US3] Create PATCH /api/tasks/{task_id}/status endpoint in backend/app/routers/tasks.py for quick status toggle
- [ ] T076 [US3] Implement toggle_task_status service function in backend/app/services/task_service.py (incomplete ↔ completed)
- [ ] T077 [US3] Update updated_at timestamp automatically in update_task and toggle_task_status per FR-018

### Frontend Implementation

- [ ] T078 [US3] Create frontend/app/tasks/[id]/page.tsx as dynamic route for task detail/edit page
- [ ] T079 [US3] Fetch single task data in frontend/app/tasks/[id]/page.tsx using GET /api/tasks/{id}
- [ ] T080 [US3] Reuse TaskForm.tsx component in edit mode (pre-populate fields with existing task data)
- [ ] T081 [US3] Implement PUT /api/tasks/{id} API call in TaskForm.tsx when in edit mode
- [ ] T082 [US3] Add visual distinction for completed tasks in TaskCard.tsx (strikethrough, different background color)
- [ ] T083 [P] [US3] Add quick toggle button to TaskCard.tsx that calls PATCH /api/tasks/{id}/status
- [ ] T084 [US3] Add optimistic UI update in TaskCard.tsx toggle (immediately update UI, revert on error)
- [ ] T085 [US3] Add error handling for 403 Forbidden responses (user tried to edit someone else's task)

**Story Completion Checkpoint**: Users can edit task details, toggle completion status with visual feedback, and see validation errors.

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P2)

**Goal**: Enable users to delete tasks they no longer need.

**Independent Test**: User creates task, deletes it, verifies it no longer appears in task list.

**Acceptance Criteria**:
1. User deletes task "Old task" → task removed from list
2. User confirms deletion → task permanently removed from database
3. User cancels deletion → task remains unchanged

### Backend Implementation

- [ ] T086 [US4] Implement backend/app/services/task_service.py delete_task(db, task_id, user_id) function with ownership validation per FR-004
- [ ] T087 [US4] Create DELETE /api/tasks/{task_id} endpoint in backend/app/routers/tasks.py calling delete_task service
- [ ] T088 [US4] Add 403 Forbidden response to DELETE /api/tasks/{task_id} if task.user_id != jwt.user_id per FR-006
- [ ] T089 [US4] Return 204 No Content on successful deletion per REST best practices
- [ ] T090 [US4] Handle 404 Not Found for already-deleted tasks (idempotency)

### Frontend Implementation

- [ ] T091 [P] [US4] Create frontend/components/ui/Modal.tsx reusable confirmation dialog component
- [ ] T092 [US4] Add delete button to TaskCard.tsx that opens confirmation Modal
- [ ] T093 [US4] Implement delete confirmation flow in TaskCard.tsx (confirm → DELETE /api/tasks/{id} → remove from list)
- [ ] T094 [US4] Add cancel button to Modal.tsx that closes dialog without deleting
- [ ] T095 [US4] Add optimistic UI update for deletion (remove from list immediately, restore on error)
- [ ] T096 [US4] Add success feedback (toast) after successful deletion per FR-020
- [ ] T097 [US4] Add error handling for 403/404 responses with user-friendly messages per FR-019

**Story Completion Checkpoint**: Users can delete tasks with confirmation dialog, see immediate feedback, and cancel if accidental.

---

## Phase 7: User Story 5 - Task Priority and Organization (Priority: P3)

**Goal**: Enable users to filter and sort tasks by priority and due date.

**Independent Test**: User creates tasks with different priorities, applies filters, verifies correct tasks displayed.

**Acceptance Criteria**:
1. User filters by "High" priority → only high-priority tasks displayed
2. User sorts by priority → tasks ordered high to low
3. User sorts by due date → tasks ordered earliest to latest

### Backend Implementation

- [ ] T098 [US5] Enhance GET /api/tasks endpoint query parameters to support ?priority=low|medium|high filter
- [ ] T099 [US5] Enhance GET /api/tasks endpoint query parameters to support ?sort=created_at|priority|due_date
- [ ] T100 [US5] Update list_tasks service to apply priority filtering when ?priority param provided
- [ ] T101 [US5] Update list_tasks service to apply sorting when ?sort param provided (default: created_at desc)
- [ ] T102 [US5] Add multiple filter support (e.g., ?status=incomplete&priority=high)

### Frontend Implementation

- [ ] T103 [P] [US5] Create frontend/components/tasks/TaskFilters.tsx as Client Component with priority dropdown and sort dropdown
- [ ] T104 [US5] Add TaskFilters component to frontend/app/tasks/page.tsx above TaskList
- [ ] T105 [US5] Implement filter state management in TaskFilters.tsx using React useState
- [ ] T106 [US5] Update task list fetch in frontend/app/tasks/page.tsx to include query params from filter state
- [ ] T107 [US5] Add "Clear Filters" button to TaskFilters.tsx to reset all filters
- [ ] T108 [US5] Add visual indicator (badge) to TaskCard.tsx showing task priority (colored dot or text)
- [ ] T109 [US5] Add due date display to TaskCard.tsx with formatting (e.g., "Due tomorrow", "Overdue")

**Story Completion Checkpoint**: Users can filter by priority, sort by multiple criteria, and see visual priority indicators on tasks.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Goal**: Final enhancements, error handling, loading states, and documentation.

### Error Handling & UX Polish

- [ ] T110 [P] Add global error boundary to frontend/app/layout.tsx for unhandled errors
- [ ] T111 [P] Add loading skeletons to frontend/app/tasks/page.tsx while fetching tasks
- [ ] T112 [P] Add loading spinner to TaskForm.tsx submit button during API call
- [ ] T113 [P] Implement toast notification system in frontend/lib/utils.ts for success/error messages
- [ ] T114 [P] Add 401 Unauthorized redirect to login page in frontend/lib/api.ts when JWT invalid
- [ ] T115 [P] Add request timeout handling (5s) to frontend/lib/api.ts per performance goals

### Database & Performance

- [ ] T116 [P] Add database connection pooling configuration to backend/app/database.py for Neon PostgreSQL
- [ ] T117 [P] Add database query logging to backend/app/database.py for debugging (development only)
- [ ] T118 [P] Verify database indexes exist on (user_id, created_at), (user_id, status), (user_id, priority) per plan.md

### Security Hardening

- [ ] T119 [P] Add rate limiting middleware to backend/app/main.py (100 requests per minute per user)
- [ ] T120 [P] Add CORS configuration to backend/app/main.py restricting to frontend origin only
- [ ] T121 [P] Add input sanitization utility to backend/app/services/task_service.py for XSS prevention per FR-025
- [ ] T122 [P] Add Content Security Policy headers to frontend/next.config.js

### Documentation

- [ ] T123 [P] Create backend/app/routers/README.md documenting all API endpoints with examples
- [ ] T124 [P] Create frontend/components/README.md documenting component usage and props
- [ ] T125 [P] Update root README.md with deployment instructions (Vercel frontend, Railway backend, Neon database)
- [ ] T126 [P] Create .env.example files at root with all required environment variables documented

### Final Validation

- [ ] T127 Verify all 25 functional requirements (FR-001 through FR-025) are implemented
- [ ] T128 Verify all 10 success criteria (SC-001 through SC-010) are met
- [ ] T129 Run manual test of complete user flow: signup → create task → view list → edit → delete
- [ ] T130 Verify user isolation: Create 2 users, ensure User A cannot access User B's tasks

---

## Task Dependencies & Execution Order

### User Story Completion Order (Priority-Based)

```
Phase 1: Setup (T001-T020)
    ↓
Phase 2: Foundation (T021-T041) [BLOCKING - Must complete before stories]
    ↓
Phase 3: US1 - Create Tasks (T042-T056) [P1 - MVP]
    ↓
Phase 4: US2 - View Task List (T057-T069) [P1 - MVP]
    ↓
Phase 5: US3 - Update Tasks (T070-T085) [P2]
    ↓
Phase 6: US4 - Delete Tasks (T086-T097) [P2]
    ↓
Phase 7: US5 - Priority/Filtering (T098-T109) [P3]
    ↓
Phase 8: Polish (T110-T130) [Final]
```

### Parallel Execution Opportunities

**Within Phase 1 (Setup)**: All tasks T001-T020 can run in parallel (marked with [P])

**Within Phase 2 (Foundation)**:
- T037-T041 (UI components) can run in parallel after T036 complete

**Within Phase 3 (US1)**:
- T050-T051 (frontend form) can run in parallel with backend tasks T042-T049

**Within Phase 4 (US2)**:
- T063-T065 (frontend components) can run in parallel with backend tasks T057-T062

**Within Phase 5 (US3)**:
- T083 (toggle button) can run in parallel with other frontend tasks

**Within Phase 8 (Polish)**: All tasks T110-T126 marked [P] can run in parallel

### Critical Path (No Parallelization Possible)

```
T021 (config) → T022 (database) → T023-T024 (migrations) → T042 (Task model) → T043-T044 (migrations) → All user story implementations
```

---

## Implementation Strategy

### MVP Scope (Minimal Viable Product)

**Recommended First Iteration**:
- Phase 1: Setup (T001-T020)
- Phase 2: Foundation (T021-T041)
- Phase 3: US1 - Create Tasks (T042-T056)
- Phase 4: US2 - View Task List (T057-T069)

**Deliverable**: Users can create and view tasks. Basic MVP demonstrable.

### Incremental Delivery

**Iteration 2** (Add Edit/Delete):
- Phase 5: US3 - Update Tasks (T070-T085)
- Phase 6: US4 - Delete Tasks (T086-T097)

**Iteration 3** (Advanced Features):
- Phase 7: US5 - Priority/Filtering (T098-T109)

**Iteration 4** (Production Ready):
- Phase 8: Polish (T110-T130)

---

## Independent Testing Per Story

**US1 (Create Tasks)**:
- Test: Create task with title → verify in database and UI
- Test: Create task without title → see validation error
- Independence: Can test without US2-US5 (check database directly)

**US2 (View Task List)**:
- Test: Create 3 tasks (via US1) → verify all 3 appear in list
- Test: Create as User A and User B → verify isolation
- Independence: Requires US1 (create), but US3-US5 not needed

**US3 (Update Tasks)**:
- Test: Create task → edit title → verify update persists
- Test: Toggle completion status → verify visual change
- Independence: Requires US1 (create) and US2 (view), but US4-US5 not needed

**US4 (Delete Tasks)**:
- Test: Create task → delete with confirmation → verify removal
- Independence: Requires US1 (create) and US2 (view), but US3 and US5 not needed

**US5 (Priority/Filtering)**:
- Test: Create tasks with different priorities → apply filter → verify results
- Independence: Requires US1 (create) and US2 (view), but US3-US4 not needed

---

## Summary

**Total Tasks**: 130 tasks

**Task Distribution**:
- Phase 1 (Setup): 20 tasks
- Phase 2 (Foundation): 21 tasks (T021-T041)
- Phase 3 (US1 - Create): 15 tasks (T042-T056)
- Phase 4 (US2 - View): 13 tasks (T057-T069)
- Phase 5 (US3 - Update): 16 tasks (T070-T085)
- Phase 6 (US4 - Delete): 12 tasks (T086-T097)
- Phase 7 (US5 - Priority): 12 tasks (T098-T109)
- Phase 8 (Polish): 21 tasks (T110-T130)

**Parallel Opportunities**: 45 tasks marked with [P] can run in parallel within their phases

**MVP Scope**: 69 tasks (Phases 1-4: Setup + Foundation + US1 + US2)

**Independent Stories**: All 5 user stories can be tested independently with clear acceptance criteria

**Format Validation**: ✅ All tasks follow checklist format `- [ ] [ID] [P?] [Story?] Description with file path`

---

**Ready for Implementation**: Tasks are immediately executable with specific file paths and clear acceptance criteria per user story.
