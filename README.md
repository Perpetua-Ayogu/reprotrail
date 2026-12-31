
# ReproTrail

**A Personal Debugging Journal for Developers**

ReproTrail is a full-stack web application that helps developers document errors, track troubleshooting attempts, and save working solutions for future reference.

Instead of losing useful fixes in terminal history, scattered notes, or browser tabs, developers can build a searchable record of problems they have encountered and how they solved them.

> **Project Status:** Work in Progress  
> Flatiron School Full-Stack Software Engineering Capstone

## Why ReproTrail?

As developers, we frequently encounter errors while building applications. Sometimes, we spend hours debugging an issue, finally solve it, and later encounter the same problem without remembering exactly how we fixed it.

ReproTrail is designed to solve this problem by providing a personal debugging journal where developers can:

- Document errors they encounter.
- Save relevant code snippets and error messages.
- Record different troubleshooting attempts.
- Track issues from Open to Resolved.
- Save successful solutions for future reference.
- Build a personal knowledge base of debugging experiences.

The goal is to make debugging more organized and help developers avoid repeatedly solving the same problems.

## Features

### Authentication

- User registration
- Secure password hashing
- Login and logout
- Flask session-based authentication
- Protected API routes
- User-specific debugging records

### Issue Management

- Create debugging issues
- View saved issues
- Edit existing issues
- Delete issues
- Track issue status

Each issue can contain:

- Issue title
- Project name
- Programming language
- Description
- Error message
- Code snippet
- Status
- Final solution
- Creation and update timestamps

### Troubleshooting Steps

The backend models and API routes are being developed to support:

- Recording attempted fixes
- Saving the outcome of each attempt
- Viewing troubleshooting history
- Updating troubleshooting steps
- Deleting troubleshooting steps

The frontend integration for this feature is still in progress.

## Technology Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React, Vite, React Router, CSS |
| Backend | Python, Flask |
| ORM | Flask-SQLAlchemy |
| Database | PostgreSQL |
| Authentication | Flask Sessions, Werkzeug |
| API | REST API with JSON |
| Version Control | Git and GitHub |

## Application Architecture

The application follows a client-server architecture.

1. The user interacts with the React frontend.
2. React sends HTTP requests to the Flask API.
3. Flask validates the requests and checks authentication.
4. Flask-SQLAlchemy interacts with PostgreSQL.
5. PostgreSQL stores and retrieves application data.
6. Flask returns JSON responses to React.
7. React updates the user interface.

```text
React Frontend
      |
      v
   Flask API
      |
      v
Flask-SQLAlchemy
      |
      v
  PostgreSQL
```

## Database Models

ReproTrail uses three main models.

### User

Stores registered user information.

Fields:

- id
- username
- email
- password_hash

A user can create and manage multiple debugging issues.

### Issue

Stores information about a debugging problem.

Fields:

- id
- user_id
- title
- description
- project_name
- programming_language
- error_message
- code_snippet
- status
- final_solution
- created_at
- updated_at

Each issue belongs to one user.

### TroubleshootingStep

Stores debugging attempts associated with an issue.

Fields:

- id
- issue_id
- step
- outcome
- created_at
- updated_at

Each troubleshooting step belongs to one issue.

### Relationships

```text
User
 |
 | One-to-Many
 v
Issue
 |
 | One-to-Many
 v
TroubleshootingStep
```

This structure allows users to maintain their own private debugging histories.

## Getting Started

### Prerequisites

Before running the application, ensure you have:

- Python and pip
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/Perpetua-Ayogu/reprotrail.git
cd reprotrail
```

### 2. Set Up the Backend

Navigate to the backend folder:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Make sure PostgreSQL is running.

Create a database called `reprotrail`.

If PostgreSQL command-line tools are available:

```bash
createdb reprotrail
```

Alternatively, if PostgreSQL is accessible through Python and your user has permission to create databases:

```bash
python -c 'import psycopg; conn = psycopg.connect("dbname=postgres", autocommit=True); conn.execute("CREATE DATABASE reprotrail"); conn.close()'
```

Create a `.env` file inside the backend directory.

Example:

```env
DATABASE_URL=postgresql+psycopg:///reprotrail
SECRET_KEY=replace-with-a-long-random-secret
```

Generate your own secure secret key. Do not commit the `.env` file to GitHub.

The example database URL assumes your PostgreSQL installation allows connections using your operating-system account.

### 4. Initialize Database Tables

For a new local database, run:

```bash
python setup_db.py
```

This creates the database tables using the SQLAlchemy models.

Note: `db.create_all()` does not update existing table structures. Database migrations will be needed for future schema changes.

### 5. Start the Flask Backend

```bash
python run.py
```

The Flask development server runs at:

http://127.0.0.1:5001

Health check endpoint:

http://127.0.0.1:5001/api/health

### 6. Set Up the React Frontend

Open another terminal.

From the project root:

```bash
cd frontend
npm install
```

Start the frontend:

```bash
npm run dev
```

Open the application at:

http://localhost:5173

During local development, Vite forwards `/api` requests to the Flask backend.

## API Endpoints

### Authentication

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/api/signup` | Register a user |
| POST | `/api/login` | Authenticate a user |
| POST | `/api/logout` | Log out a user |
| GET | `/api/me` | Get current user |

### Issues

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/issues` | Retrieve user's issues |
| POST | `/api/issues` | Create an issue |
| GET | `/api/issues/:id` | Retrieve an issue |
| PUT | `/api/issues/:id` | Update an issue |
| DELETE | `/api/issues/:id` | Delete an issue |

### Troubleshooting Steps

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | `/api/troubleshooting_steps` | Create a step |
| GET | `/api/issues/:id/troubleshooting_steps` | Retrieve issue steps |
| GET | `/api/troubleshooting_steps/:id` | Retrieve one step |
| PUT | `/api/troubleshooting_steps/:id` | Update a step |
| DELETE | `/api/troubleshooting_steps/:id` | Delete a step |

Some endpoints and integration flows are still being tested.

## Development Progress

### Completed or Implemented

- [x] Initial project setup
- [x] React and Vite configuration
- [x] Flask backend setup
- [x] PostgreSQL database configuration
- [x] User model
- [x] Issue model
- [x] TroubleshootingStep model
- [x] Signup and login forms
- [x] Password hashing implementation
- [x] Flask session authentication routes
- [x] Dashboard components
- [x] React Router navigation
- [x] Issue CRUD API implementation
- [x] Issue forms and detail components

### Still to Complete

- [ ] Complete authentication integration testing
- [ ] Fully test Issue CRUD operations
- [ ] Connect troubleshooting steps to the frontend
- [ ] Test troubleshooting step CRUD
- [ ] Implement issue search
- [ ] Add filtering by programming language and status
- [ ] Improve form validation
- [ ] Improve responsive styling
- [ ] Add automated backend and frontend tests
- [ ] Improve error handling
- [ ] Prepare deployment
- [ ] Complete capstone presentation and reflection

## Future Enhancements

The following features are ideas for future development and are not part of the initial capstone scope.

### AI-Powered Debugging Suggestions

Use previously saved debugging solutions to suggest relevant fixes when users encounter similar problems.

### VS Code Extension

Allow developers to save selected error messages and code snippets directly from Visual Studio Code into ReproTrail.

## Security Considerations

ReproTrail uses password hashing rather than storing plaintext passwords.

Flask sessions manage user authentication.

Backend routes are designed to restrict issue access to the user who owns each record.

Environment variables are used to keep database credentials and secret keys outside the source code.

Before production deployment, additional security work will include:

- CSRF protection
- Secure cookie configuration
- Production secret management
- Database migrations
- Additional security testing

## Project Purpose

ReproTrail is being developed as a full-stack software engineering capstone project.

The project provides hands-on experience with:

- React components and state management
- React Router
- Controlled forms
- REST API development
- Python and Flask
- SQLAlchemy ORM
- PostgreSQL and relational databases
- User authentication
- Database relationships
- CRUD operations
- Frontend and backend integration

## Project Status

**ReproTrail is currently under development.**

The project will continue to be improved as the remaining functionality is implemented, integrated, and tested.
