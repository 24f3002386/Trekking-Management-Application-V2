# Trekking Management Application V2

A full-stack web application designed to manage trekking operations, user bookings, trek staff activities, and administrative tasks through a centralized platform.

## Overview

The Trekking Management Application V2 provides separate functionalities for administrators, trek staff, and trekkers. It aims to simplify trek management, booking operations, and communication through a web-based system.

## Key Features

- **Authentication:** User registration and login.
- **Role-Based Access Control (RBAC):** Role-specific access and functionality.
- **Admin Dashboard:** Administrative management and monitoring.
- **Trek Staff Dashboard:** Staff operations and trek-related activities.
- **Trekker Dashboard:** Trek browsing, booking, and history management.
- **Booking Management:** Manage trekking bookings.
- **Background Jobs:** Celery-based jobs for reminders, monthly reports, and CSV exports.
- **CSV Export:** Export relevant application data.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Backend web framework |
| SQLAlchemy | Database ORM |
| Vue.js | Frontend development |
| JavaScript | Frontend functionality |
| CSS | User interface styling |
| Celery | Background task processing |
| Git & GitHub | Version control |

## Project Structure

```text
TMA-2/
│
├── backend/
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── utils.py
│   ├── app.py
│   ├── celery_app.py
│   ├── tasks.py
│   │
│   └── routes/
│       ├── __init__.py
│       ├── auth_routes.py
│       ├── admin_routes.py
│       ├── staff_routes.py
│       └── user_routes.py
│
├── frontend/
│   ├── public/
│   └── src/
│       ├── components/
│       ├── views/
│       │   ├── admin/
│       │   ├── staff/
│       │   └── user/
│       ├── router/
│       ├── assets/
│       ├── App.vue
│       ├── main.js
│       ├── api.js
│       ├── auth.js
│       └── export.js
│
├── README.md
├── REQUIREMENTS_CHECKLIST.md
└── .gitignore
```

## Prerequisites

Install the following before running the application:

- Python
- Node.js and npm
- Git
- Redis or another configured Celery broker, if required by the project configuration

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/24f3002386/Trekking-Management-Application-V2.git
cd Trekking-Management-Application-V2
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Activate it on Linux/WSL:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the backend using the configured application entry point:

```bash
python app.py
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the frontend development server:

```bash
npm run dev
```

Open the local URL displayed in your terminal.

### 4. Background Tasks

Celery is used for background processing, including reminders, monthly reports, and CSV export tasks.

Configure and start the Celery worker using the broker and application settings defined in the backend configuration.

## Development Milestones

| Milestone | Description |
|---|---|
| Milestone 0 | Project repository setup |
| Milestone 1 | Database models and schema |
| Milestone 2 | Authentication and role-based access |
| Milestone 3 | Admin dashboard and management |
| Milestone 4 | Trek staff dashboard and operations |
| Milestone 5 | Trekker dashboard, booking and history |
| Milestone 6 | Celery jobs – reminders, monthly report, CSV export |
| Final | Requirements checklist |

## Version Control

This project uses Git and GitHub for version control.

Repository: [Trekking Management Application V2](https://github.com/24f3002386/Trekking-Management-Application-V2)

## Project Goal

The goal of this project is to develop a centralized trekking management platform that makes administrative work, staff operations, and trekker booking activities easier to manage.

---

**Trekking Management Application V2**  
Full-Stack Web Application Project