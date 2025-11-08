# Mini CRM – Customer Relationship Management System

## Overview
A modern, full-stack CRM solution built with Django and Vue 3. This application helps teams manage leads, contacts, and communications efficiently. It features role-based access control, automated reminders, and a comprehensive audit trail.

## 🚀 Features

### User Management
- **Role-based access control** (Manager/Agent)
- Secure JWT authentication
- User profile management

### Lead & Contact Management
- Create and track leads through different stages
- Manage contact information
- Assign leads to team members
- Track all communications

### Task Management
- Schedule and manage reminders
- Set due dates for follow-ups
- View upcoming tasks

### Communication
- Log emails, calls, and meetings
- Add notes to leads and contacts
- Track all interactions in one place

### Reporting
- Audit trail of all changes
- Filter and search functionality
- Exportable reports

## 🛠️ Tech Stack

### Backend
- **Django 4.2** with Django REST Framework 3.14
- **PostgreSQL 15** for reliable data storage
- **Celery 5.3** with **Redis** for task scheduling
- **JWT Authentication** for secure API access
- **WhiteNoise** for static file serving

### Frontend
- **Vue 3** with **Vite** for fast development
- **Vue Router** for navigation
- **Pinia** for state management
- **Axios** for API communication
- **TailwindCSS** for styling

### Development & Deployment
- **Docker Compose** for containerization
- **Gunicorn** as production server
- **Nginx** (optional, for production)

## 📦 Getting Started

### Prerequisites
- Docker and Docker Compose
- Node.js 16+ (for local frontend development)
- Python 3.11+ (for local backend development)

## 🚀 Quick Start with Docker

### 1. Clone the Repository
```bash
git clone https://github.com/AliAbedAlHadi/crm-assessment.git
cd crm-assesments
```

### 2. Set Up Environment
```bash
# Copy environment variables
cp backend/.env.example backend/.env
```

### 3. Start Services
```bash
# Build and start all containers
docker compose up --build -d
```

### 4. Initialize Database
```bash
# Run migrations
docker compose exec web python manage.py migrate

# Seed demo data (includes test users)
docker compose exec web python manage.py seed_demo

# Optional: Generate more test data (10 leads by default)
docker compose exec web python manage.py seed_more_demo
# Or specify number of leads
docker compose exec web python manage.py seed_more_demo --leads 15
```

### 5. Access the Application
- 🌐 **Frontend**: http://localhost:5173
- ⚙️ **API**: http://localhost:8000/api
- 🔐 **Admin**: http://localhost:8000/admin

### Demo Accounts
**Manager** (Full Access):
- Username: `manager`
- Password: `manager123`

**Agent** (Restricted Access):
- Username: `agent`
- Password: `agent123`

### Useful Commands
```bash
# View logs
docker compose logs -f service_name  # web, frontend, celery_worker

# Run management commands
docker compose exec web python manage.py createsuperuser

# Stop all services
docker compose down
```

## Local Development (without Docker)
Prereqs: Python 3.11.9, PostgreSQL 15, Redis.

```
python -m venv .venv && . .venv/Scripts/activate  # Windows PowerShell: . .venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
copy backend\.env.example backend\.env
# Edit DATABASE_URL to point to your local Postgres
python backend/manage.py makemigrations core
python backend/manage.py migrate
python backend/manage.py runserver 0.0.0.0:8000
```

Frontend:
```
cd frontend
npm install
npm run dev
```

## Backend Details
Project: `crm_backend`
App: `core`

### Models
- User (extends AbstractUser): `role` in {manager, agent}
- Lead: `id, name, status, owner, created_at, updated_at`
- Contact: `id, lead, name, email, phone, created_at, updated_at`
- Note: `id, lead, content, created_by, created_at`
- Reminder: `id, lead, reminder_text, remind_at, created_by`
- Correspondence: `id, contact, type[email|call|meeting], summary, date, created_by`
- AuditLog: `entity_type, entity_id, changed_by, changes(JSON), changed_at`

### Auth & Roles
- JWT via `djangorestframework-simplejwt`
- Manager: Full access
- Agent: Cannot DELETE leads or contacts (enforced by custom permission)

### API Endpoints
- Auth:
  - POST `/api/auth/login/` → { access, refresh }
  - POST `/api/auth/refresh/`
  - POST `/api/auth/register/`
  - GET `/api/users/me/`
- Leads: `/api/leads/` (CRUD)
  - Filter: `?status=...&owner=...&created_at_after=YYYY-MM-DD&created_at_before=YYYY-MM-DD`
  - Search: `?search=<text>` (name, status, owner username)
- Contacts: `/api/contacts/` (CRUD)
  - Filter by lead: `?lead=<lead_id>`
- Notes (nested): `/api/leads/<lead_id>/notes/` (list, create)
- Reminders: `/api/reminders/` (CRUD) – schedules Celery task to log/print reminder at `remind_at`
- Correspondence: `/api/correspondence/` (CRUD)

### Audit Trail
- Signals log changes on pre_save for Lead and Contact into `AuditLog`

### Celery
- Broker/Backend: Redis
- Task: `core.tasks.send_reminder(reminder_id, lead_id, reminder_text)`

## Frontend Details
- Auth: Login page stores JWT access token; `Authorization: Bearer <token>` via Axios interceptor
- Role-based UI: Agents cannot see dangerous delete actions (also enforced by API)
- Screens:
  - Leads list with search; create/delete
  - Lead details with contacts, notes link
  - Notes per lead
  - Reminders list + schedule
  - Correspondence list + log

## Example Users
Run seeder:
```
docker compose exec web python manage.py seed_demo
```
- Manager: `manager / manager123`
- Agent: `agent / agent123`

## Seed More Demo Data
Create a richer dataset with realistic values and relationships:

```
# Docker
docker compose exec web python manage.py seed_more_demo --leads 10

# Local
python backend/manage.py seed_more_demo --leads 10
```

What it creates per lead:
- 2–3 contacts
- 2 notes
- 1–2 reminders (scheduled 1–21 days in the future)
- For each contact: 1–2 correspondence items

Sample output:
```
Creating 10 leads with related data...
More demo data seeded successfully: leads=10, contacts=25, notes=20, reminders=15, correspondence=30
```

## Running Commands
- Migrations: `docker compose exec web python manage.py migrate`
- Superuser: `docker compose exec web python manage.py createsuperuser`
- Celery logs: `docker compose logs -f celery_worker`

## Testing (basic suggestion)
- Add DRF APITestCase smoke tests under `backend/core/tests/`

## Design Decisions
- SimpleJWT for stateless auth
- Custom permission to enforce no-delete for agents server-side
- django-filter + DRF search/order for flexible querying
- Celery ETA scheduling for reminders
- Signals + JSONField for compact audit trail

## 🎥 Video Walkthrough Guide

### 1. Key Architecture Choices

**Monolithic Backend with Microservices Principles**
- Chose Django + DRF for rapid development with built-in admin
- Used Docker Compose for service isolation (Postgres, Redis, Celery)
- JWT for stateless authentication across services
- Simple role-based access control (Manager/Agent)

**Frontend Decisions**
- Vue 3 with Composition API for better code organization
- Pinia for state management (lighter than Vuex)
- TailwindCSS for rapid UI development
- Axios for API communication with interceptors for auth

**Data Flow**
- RESTful API design with JSON:API conventions
- Optimistic UI updates for better perceived performance
- WebSocket could be added for real-time updates

### 2. Handling Assumptions

**User Roles**
- Assumed two main roles: Managers and Agents
- Managers have full CRUD access
- Agents can only view and update (no deletes)

**Data Model**
- Leads as primary entities with status tracking
- Contacts as separate but related to leads
- Notes and Reminders as supporting models
- Audit trail for all changes

**Performance**
- Pagination assumed for large datasets
- Caching layer could be added if needed
- Frontend optimizations for mobile responsiveness

### 3. Trade-offs Made

**Simplicity vs Features**
- Chose to implement core CRM features first
- Deferred advanced features (like email integration)
- Used Django admin instead of custom admin panel

**Development Speed vs Optimization**
- Used ORM for rapid development
- Could optimize complex queries later
- Frontend bundle size could be reduced with code-splitting

**Security vs Usability**
- JWT for stateless auth (simpler but harder to revoke)
- Basic role-based access control
- Could add more granular permissions later

### 4. Current Limitations & Future Improvements

**Immediate Limitations**
1. Basic pagination in list views
2. No email notifications
3. Limited role management UI
4. No data export functionality

**Proposed Improvements**

**Short-term (1-2 weeks)**
- [ ] Add pagination to all list endpoints
- [ ] Implement email notifications for reminders
- [ ] Enhance role management UI
- [ ] Add data export (CSV/Excel)

**Mid-term (1 month)**
- [ ] Real-time updates with WebSockets
- [ ] File attachments for notes
- [ ] Advanced reporting dashboard
- [ ] API rate limiting

**Long-term**
- [ ] Mobile app (React Native)
- [ ] AI-powered lead scoring
- [ ] Third-party integrations (Slack, Google Calendar)
- [ ] Multi-tenant support
