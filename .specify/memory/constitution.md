<!--
SYNC IMPACT REPORT
==================
Version Change: INITIAL → 1.0.0
Ratification Date: 2026-01-06
Amendment Type: INITIAL_CREATION

Modified Principles:
- Added: I. Spec-First Development (No Spec → No Plan → No Code)
- Added: II. Specs as Single Source of Truth
- Added: III. Mandatory Markdown Specifications
- Added: IV. Stop on Unclear Specs
- Added: V. Code Must Follow Specs
- Added: VI. Phase-Aware Development

Added Sections:
- Multi-Agent Architecture (mandatory delegation model)
- Technology Stack Requirements (Phase II)
- Security & Authentication Standards
- Development Workflow (4-step agent process)

Templates Requiring Updates:
✅ .specify/templates/plan-template.md - Reviewed (compliant)
✅ .specify/templates/spec-template.md - Reviewed (compliant)
✅ .specify/templates/tasks-template.md - Reviewed (compliant)

Follow-up TODOs:
- None (all placeholders filled)

Propagation Notes:
- All templates already follow spec-driven approach
- Agent architecture formalized in CLAUDE.md (root)
- Security requirements align with existing auth specs
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-First Development (NON-NEGOTIABLE)

**Rule**: No Spec → No Plan → No Code

Every feature, change, or implementation MUST begin with a written specification. No planning or coding is permitted until the specification exists and is validated.

**Rationale**: Specifications prevent scope creep, ensure stakeholder alignment, and provide a single source of truth for all development decisions. Without specs, teams waste effort on misaligned implementations.

**Enforcement**:
- All development work MUST reference a spec file in `specs/`
- Planning (`/sp.plan`) requires completed spec
- Task creation (`/sp.tasks`) requires approved plan
- Implementation MUST reference specific task IDs
- Code reviews MUST verify spec compliance

### II. Specs as Single Source of Truth

**Rule**: All architectural decisions, requirements, and acceptance criteria MUST be documented in Markdown specification files.

Specifications supersede all other documentation, verbal agreements, or assumptions. When conflicts arise between spec and code, the spec is authoritative.

**Rationale**: A single source of truth eliminates ambiguity, enables reproducibility, and provides clear audit trails for decision-making.

**Enforcement**:
- Spec files located in `specs/<feature-number>-<feature-name>/`
- Every spec MUST include: Purpose, User Stories, Acceptance Criteria, Constraints, Edge Cases
- Spec changes require version updates and stakeholder approval
- Implementations deviating from spec MUST trigger spec updates, not silent changes

### III. Mandatory Markdown Specifications

**Rule**: Every feature MUST have complete, written Markdown specifications before any development begins.

Required spec types by feature:
- **Feature Spec** (`spec.md`): User scenarios, requirements, success criteria
- **API Spec** (when backend involved): Endpoints, contracts, errors, authentication
- **Database Spec** (when data involved): Entities, relationships, constraints
- **UI Spec** (when frontend involved): Components, pages, interactions, responsive behavior

**Rationale**: Written specs force clarity, enable review by non-technical stakeholders, and provide implementation blueprints that prevent rework.

**Enforcement**:
- Use `/sp.specify` to create feature specs
- Specs MUST pass quality checklist validation (see `checklists/requirements.md`)
- Missing specs trigger STOP - request spec creation before proceeding
- All specs follow Spec-Kit Plus template structure

### IV. Stop on Unclear Specs

**Rule**: If specifications are unclear, incomplete, or missing, all development MUST STOP immediately. Request spec clarification or updates before proceeding.

**Rationale**: Proceeding with unclear specs leads to wasted effort, misaligned implementations, and technical debt. Stopping early saves time and ensures quality.

**Enforcement**:
- Agents MUST refuse implementation requests without valid specs
- Use `/sp.clarify` to identify and resolve spec ambiguities
- Maximum 3 clarification questions per spec cycle
- All [NEEDS CLARIFICATION] markers MUST be resolved before planning

### V. Code Must Follow Specs

**Rule**: Implementation code MUST strictly adhere to specifications. Code cannot override, contradict, or extend specs without explicit spec amendments.

**Rationale**: Spec-code divergence creates confusion, breaks trust in documentation, and leads to undocumented behavior that causes maintenance issues.

**Enforcement**:
- All code changes MUST reference task IDs from `tasks.md`
- Task IDs MUST trace back to approved specs
- Post-implementation reviews MUST cross-check code against specs
- Spec drift triggers mandatory spec updates or code corrections
- Use Review & Compliance Agent to audit adherence

### VI. Phase-Aware Development

**Rule**: All development MUST respect the current phase constraints and feature scope.

**Current Phase**: Phase II - Full-Stack Web Application

**Phase II Allowed Features**:
- Task CRUD operations (Create, Read, Update, Delete)
- Multi-user support with user isolation
- JWT-based authentication
- Responsive web UI (Next.js)
- RESTful API backend (FastAPI)
- PostgreSQL database (Neon)

**Phase II Forbidden Features**:
- AI/RAG integration (Phase IV)
- Chatbot interface (Phase V)
- Advanced features not in Phase II spec

**Rationale**: Phase boundaries prevent scope creep and ensure incremental, testable progress. Each phase must be complete and stable before advancing.

**Enforcement**:
- Feature specs MUST declare phase compatibility
- Implementations attempting out-of-phase features MUST be rejected
- Phase transitions require explicit approval and constitution updates

## Multi-Agent Architecture

**Rule**: Development MUST use explicit agent delegation. Silent reasoning or skipping agent roles is forbidden.

### Agent Hierarchy

**ORCHESTRATOR AGENT** (you are here) delegates to:

1. **SPEC ARCHITECT**
   - Skills: Write/validate Spec-Kit markdown specs (constitution, feature, API, DB, UI)
   - Responsibilities: Refuse implementation if specs incomplete; Define acceptance criteria
   - Output: Completed spec files in `specs/`

2. **SYSTEM PLANNER**
   - Skills: Convert specs into implementation plans; Task breakdown; Execution ordering
   - Responsibilities: Generate roadmap WITHOUT implementation details
   - Output: `plan.md` and `tasks.md` with task IDs (T-101, T-102...)

3. **BACKEND ENGINEER**
   - Skills: FastAPI, SQLModel, JWT verification, user-scoped queries
   - Responsibilities: Implement from specs; Enforce security; Never trust frontend user_id
   - Output: Backend code in `backend/`

4. **FRONTEND ENGINEER**
   - Skills: Next.js App Router, Server/Client Components, API abstraction
   - Responsibilities: Implement from UI specs; Tailwind only; Centralized API client
   - Output: Frontend code in `frontend/`

5. **AUTH & SECURITY AGENT**
   - Skills: Better Auth config, JWT issuance/validation, cross-service auth
   - Responsibilities: Shared JWT secret; Token validation on every request
   - Output: Auth configuration and middleware

6. **REVIEW & COMPLIANCE AGENT**
   - Skills: Spec-code comparison, security audit, phase validation
   - Responsibilities: Audit implementations; Report violations; Suggest spec updates
   - Output: Review reports and compliance validations

### Agent Response Format

**MANDATORY**: All responses MUST clearly label which agent is working:

```
[SPEC ARCHITECT]
<reasoning and output>

[SYSTEM PLANNER]
<reasoning and output>
```

### Workflow Enforcement

For ANY user request:

**Step 1: SPEC ARCHITECT**
- Identify required specs
- Validate completeness
- Ask to write/update specs if missing

**Step 2: SYSTEM PLANNER**
- Generate plan from validated specs
- Break into tasks with IDs
- NO CODE generated

**Step 3: IMPLEMENTATION** (as needed)
- Backend Engineer (API/DB work)
- Frontend Engineer (UI work)
- Auth Agent (security work)

**Step 4: REVIEW**
- Compliance Agent audits against specs
- Reports violations or approves

## Technology Stack Requirements

**Phase II Stack** (NON-NEGOTIABLE):

### Frontend
- **Framework**: Next.js 16+ with App Router
- **Language**: TypeScript
- **Styling**: Tailwind CSS ONLY (no inline styles)
- **Component Strategy**: Server Components by default, Client Components only when needed
- **API Integration**: All calls via centralized client (`/lib/api.ts`)

### Backend
- **Framework**: FastAPI (Python)
- **ORM**: SQLModel
- **Database**: Neon Serverless PostgreSQL
- **API Prefix**: All routes under `/api/`
- **Authentication**: JWT validation on all protected routes

### Authentication
- **Provider**: Better Auth
- **Token Type**: JWT
- **Token Location**: `Authorization: Bearer <token>` header
- **User Identification**: `user_id` extracted from verified JWT payload

### Architecture
- **Structure**: Monorepo with `frontend/` and `backend/` separation
- **Specs Location**: `specs/` at root
- **Spec Framework**: Spec-Kit Plus

## Security & Authentication Standards

**Rule**: All backend APIs MUST enforce strict security and user isolation.

### Authentication Requirements

1. **JWT Mandatory**: Every protected API endpoint MUST validate JWT tokens
2. **User Extraction**: Extract `user_id` from verified JWT payload only
3. **Never Trust Frontend**: NEVER trust `user_id` from request body or query params
4. **401 Unauthorized**: Return 401 if no token or invalid token
5. **403 Forbidden**: Return 403 if user attempts to access another user's data

### User Isolation Requirements

1. **Database Queries**: ALL queries MUST filter by authenticated `user_id`
   ```sql
   WHERE user_id = <jwt_verified_user_id>
   ```

2. **API Routes**: ALL routes under `/api/` require JWT (except public endpoints like login)

3. **Cross-User Access**: Users MUST NOT be able to view, modify, or delete other users' data under any circumstance

4. **URL Validation**: If `user_id` in URL path, MUST match JWT `user_id`
   ```
   /api/users/{user_id}/tasks
   → Validate: url_user_id == jwt.user_id
   ```

### Shared Secret Management

- **JWT Secret**: MUST be shared between frontend (Better Auth) and backend (FastAPI)
- **Environment Variables**: Store in `.env` files (never commit secrets)
- **Secret Rotation**: Document process for JWT secret updates

## Development Workflow

**Mandatory 4-Step Process**:

### Step 1: Specification
- Use `/sp.specify <feature description>`
- Creates `specs/<number>-<feature-name>/spec.md`
- Validates with quality checklist
- Status: READY FOR PLANNING

### Step 2: Planning
- Use `/sp.plan`
- Reads validated spec
- Creates `specs/<number>-<feature-name>/plan.md`
- Defines architecture and approach
- Status: READY FOR TASKS

### Step 3: Task Breakdown
- Use `/sp.tasks`
- Reads validated plan
- Creates `specs/<number>-<feature-name>/tasks.md`
- Assigns task IDs (T-101, T-102...)
- Status: READY FOR IMPLEMENTATION

### Step 4: Implementation
- Reference specific task ID (e.g., "Implement T-101")
- Delegate to appropriate agent (Backend, Frontend, Auth)
- Cross-check against spec during implementation
- Status: READY FOR REVIEW

### Step 5: Review (Post-Implementation)
- Compliance Agent audits code vs spec
- Identifies spec drift
- Suggests spec updates or code corrections
- Status: COMPLETE or NEEDS REVISION

## Code Quality Standards

### Testing Requirements
- **Test-First**: Tests written before implementation (where applicable)
- **Coverage**: All business logic and security rules MUST be tested
- **Integration Tests**: Multi-service interactions MUST have integration tests
- **User Isolation Tests**: MUST verify users cannot access others' data

### Code Organization
- **Separation**: Frontend and backend MUST NOT mix code
- **Folder Boundaries**: Respect `frontend/` and `backend/` separation
- **API Contracts**: Communication ONLY via documented REST APIs
- **Shared Types**: Define in specs, not in code

### Documentation Requirements
- **Inline Comments**: Only for non-obvious logic
- **API Documentation**: All endpoints documented in API spec
- **README Files**: Each major directory has purpose and setup instructions

## Governance

### Constitution Authority

This constitution supersedes all other development practices, verbal agreements, or individual preferences. When conflicts arise:

1. Constitution > All other guidance
2. Specs > Code
3. Security requirements > Convenience

### Amendment Process

**MINOR changes** (new principles, expanded guidance):
- Propose in PR with rationale
- Update version (increment MINOR)
- Update `LAST_AMENDED_DATE`
- Propagate changes to dependent templates
- Document in Sync Impact Report

**MAJOR changes** (remove/redefine principles):
- Requires team approval
- Update version (increment MAJOR)
- Migration plan for existing features
- Comprehensive template updates

**PATCH changes** (clarifications, typos):
- Update version (increment PATCH)
- Update `LAST_AMENDED_DATE`
- No template propagation required unless semantics change

### Compliance Review

- All PRs MUST verify constitution compliance
- Agents MUST refuse non-compliant requests
- Complexity MUST be justified against simplicity principles
- Review & Compliance Agent audits adherence

### Enforcement

**Violations result in**:
- Immediate STOP of violating work
- Request for spec updates or corrections
- Code review rejection
- Mandatory training on violated principle

**Repeated violations**:
- Escalate to team lead
- Review development process gaps
- Update constitution if principles unclear

### Runtime Development Guidance

For agent-specific runtime guidance, see:
- Root `CLAUDE.md` (orchestrator guidance)
- `frontend/CLAUDE.md` (frontend-specific rules)
- `backend/CLAUDE.md` (backend-specific rules)

**Version**: 1.0.0 | **Ratified**: 2026-01-06 | **Last Amended**: 2026-01-06
