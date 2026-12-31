
# ReproTrail

**A Personal Debugging Journal for Developers**

ReproTrail is a full-stack web application I built to help developers keep track of errors, troubleshooting attempts, and solutions in one place.

Instead of fixing an error and struggling to remember the solution later, developers can save the problem, the code involved, and what worked.

**Project:** Flatiron School Project 3 — Full-Stack Application with Authentication

**Status:** Core MVP completed and tested locally.

## Why I Built ReproTrail

Sometimes you can spend hours debugging an error, finally solve it, and encounter the same problem again weeks later.

I built ReproTrail to make it easier for developers to keep their debugging experiences organized and return to solutions whenever they need them.

## Features

### User Authentication

- User registration
- Login and logout
- Secure password hashing
- Flask session-based authentication
- Protected routes
- User-specific debugging records

### Issue Management

- Create new debugging issues
- View saved issues
- Update existing issues
- Delete issues
- Track issue status
- Save error messages and code snippets
- Document final solutions

Issues can be marked as Open, In Progress, or Resolved.

### Dashboard

The dashboard allows users to:

- View their total number of issues
- See open and resolved issue counts
- Access recent issues
- Navigate to their saved debugging records

### Troubleshooting Steps

The backend includes API endpoints for creating, viewing, editing, and deleting troubleshooting steps.

Each step belongs to a specific debugging issue and can record the attempted fix and its outcome.

The current GitHub frontend focuses on issue creation and management. A separate troubleshooting-step interface can be added later.

## Technologies Used

| Frontend | Backend | Database |
| --- | --- | --- |
| React | Python | PostgreSQL |
| Vite | Flask | SQLAlchemy |
| React Router | Flask-SQLAlchemy | |
| CSS | Werkzeug | |

## How ReproTrail Works

1. A user creates an account or logs in.
2. Flask verifies authentication.
3. The user opens their dashboard.
4. They can create a debugging issue.
5. The issue is saved in PostgreSQL.
6. They can view, update, or delete their issues.
7. They can record final solutions for future reference.

## Database Structure

ReproTrail uses three main models.

### User
Stores account information.

### Issue
Stores debugging problems, error messages, code snippets, statuses, and solutions.

### TroubleshootingStep
Stores troubleshooting attempts and their outcomes.

Relationships:

- One User can have many Issues.
- One Issue can have many TroubleshootingSteps.

## Installation

### Clone the Repository

```bash
git clone https://github.com/Perpetua-Ayogu/reprotrail.git
cd reprotrail
```

### Backend Setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Create a PostgreSQL database named `reprotrail`.

Create a `.env` file inside the backend directory:

```env
DATABASE_URL=postgresql+psycopg:///reprotrail
SECRET_KEY=your-secure-random-secret
```

The example database URL assumes PostgreSQL allows a connection from your local operating-system account. Adjust it for your own configuration.

Never commit your `.env` file to GitHub.

Initialize the database:

```bash
python setup_db.py
```

Start the backend:

```bash
python run.py
```

The Flask backend runs at:

http://127.0.0.1:5001

### Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open:

http://localhost:5173

## API Endpoints

### Authentication

| Method | Endpoint |
| --- | --- |
| POST | /api/signup |
| POST | /api/login |
| POST | /api/logout |
| GET | /api/me |

### Issues

| Method | Endpoint |
| --- | --- |
| GET | /api/issues |
| POST | /api/issues |
| GET | /api/issues/:id |
| PUT | /api/issues/:id |
| DELETE | /api/issues/:id |

### Troubleshooting Steps

| Method | Endpoint |
| --- | --- |
| POST | /api/troubleshooting_steps |
| GET | /api/issues/:id/troubleshooting_steps |
| GET | /api/troubleshooting_steps/:id |
| PUT | /api/troubleshooting_steps/:id |
| DELETE | /api/troubleshooting_steps/:id |

## Testing and Project Status

I have completed and tested the core MVP locally, including authentication and issue management.

The application is currently designed to run locally and has not been publicly deployed.

## Challenges and What I Learned

Building ReproTrail helped me understand how React, Flask, and PostgreSQL work together in a full-stack application.

I also gained more experience with:

- React components and state management
- Building REST APIs
- Authentication and password hashing
- PostgreSQL database relationships
- CRUD operations
- Debugging frontend and backend errors
- Connecting the frontend to a database through Flask

## Future Improvements

- A dedicated troubleshooting-step interface
- Search and filtering
- AI-powered debugging suggestions
- VS Code integration
- Additional automated tests
- Production deployment

## Author

Built by Perpetua Ayogu as part of Flatiron School Project 3.

GitHub:
https://github.com/Perpetua-Ayogu
