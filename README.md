# OpenTrello

**An open-source project management platform inspired by Trello.**

OpenTrello helps teams organize their work, collaborate, manage tasks, and track project progress through boards, sections, and issues.

---

## Table of Contents

1. [About the Project](#about-the-project)
2. [Features](#features)
3. [Tech Stack](#tech-stack)
4. [Project Structure](#project-structure)
5. [Getting Started](#getting-started)
6. [Environment Configuration](#environment-configuration)
7. [Running the Project](#running-the-project)
8. [Database Migrations](#database-migrations)
9. [Development Workflow](#development-workflow)
10. [Branch and Commit Guidelines](#branch-and-commit-guidelines)
11. [Pull Request Process](#pull-request-process)
12. [Code Guidelines](#code-guidelines)
13. [Testing](#testing)
14. [Security](#security)
15. [Contributing](#contributing)
16. [License](#license)

---

## About the Project

OpenTrello is a collaborative project management application that allows users to organize projects and manage tasks efficiently.

Users can create organizations, manage boards, organize tasks into sections, assign issues to team members, and track project progress.

The goal is to build a clean, maintainable, and scalable application while following practical software engineering and open-source collaboration practices.

## Features

### Planned Features

- User registration and authentication.
- User login and logout.
- Organization creation and management.
- Organization membership and roles.
- Board creation and management.
- Sections to organize issues.
- Issue creation, updating, and deletion.
- Issue assignment to team members.
- Issue priorities and due dates.
- Comments and collaboration.
- Drag-and-drop issue management.
- Responsive user interface.

> Features will be implemented incrementally. Check the GitHub Issues and Projects board for current development tasks.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML5 |
| Styling | CSS3 |
| Frontend Logic | Vanilla JavaScript |
| Backend | Python |
| API Framework | FastAPI |
| ORM | SQLAlchemy |
| Database | PostgreSQL |
| Database Provider | Neon |
| Migrations | Alembic |
| Dependency Management | uv |
| Testing | Pytest |
| Version Control | Git and GitHub |

## Project Structure

```text
info_trello/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── auth.py
│   │   │
│   │   ├── routes/
│   │   │   ├── auth.py
│   │   │   ├── organizations.py
│   │   │   ├── boards.py
│   │   │   └── issues.py
│   │   │
│   │   └── services/
│   │       └── auth_service.py
│   │
│   ├── tests/
│   ├── alembic/
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── .python-version
│   └── .env.example
│
├── frontend/
│   ├── index.html
│   ├── pages/
│   ├── css/
│   ├── js/
│   └── assets/
│
├── .gitignore
└── README.md
```

### Backend responsibilities

| File / Directory | Responsibility |
|---|---|
| `main.py` | FastAPI application and router registration |
| `database.py` | Database connection and session management |
| `models.py` | SQLAlchemy database models |
| `schemas.py` | Pydantic request and response schemas |
| `auth.py` | Authentication and security utilities |
| `routes/` | API endpoints |
| `services/` | Application business logic |
| `tests/` | Backend automated tests |
| `alembic/` | Database schema migrations |

### Frontend responsibilities

- `index.html`: Application entry point.
- `pages/`: Login, signup, dashboard and other pages.
- `css/`: Application styling.
- `js/`: API communication and frontend logic.
- `assets/`: Images, icons and other static resources.

---

## Getting Started

Follow these instructions to set up the project locally.

### Prerequisites

Install the following tools before starting:

- Python 3.12+
- Git
- uv
- A PostgreSQL database (Neon or local PostgreSQL)
- A modern web browser

### 1. Clone the repository

```bash
git clone https://github.com/Amagicia/info_trello.git

cd info_trello
```

### 2. Set up the backend

Navigate to the backend directory:

```bash
cd backend
```

Install the required Python version:

```bash
uv python install 3.12
```

Install project dependencies:

```bash
uv sync
```

This command automatically creates the virtual environment and installs dependencies from `uv.lock`.

You do not need to activate `.venv` manually when using `uv run`.

### 3. Configure environment variables

Create your local environment file:

```bash
cp .env.example .env
```

Update `.env` with your own configuration.

See [Environment Configuration](#environment-configuration).

### 4. Set up the frontend

Open another terminal:

```bash
cd frontend
```

No frontend package installation is required for the current HTML, CSS and Vanilla JavaScript setup.

---

## Environment Configuration

The backend requires environment variables for database connectivity and application security.

Example `.env.example`:

```env
DATABASE_URL=postgresql+psycopg://username:password@host/database?sslmode=require

JWT_SECRET=replace-with-a-secure-random-secret

FRONTEND_ORIGIN=http://localhost:5500

COOKIE_SECURE=false
```

### Environment variables

| Variable | Description |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string |
| `JWT_SECRET` | Secret used for signing authentication tokens |
| `FRONTEND_ORIGIN` | Allowed frontend origin for CORS |
| `COOKIE_SECURE` | Set to `true` when using HTTPS in production |

**Important:**

- Never commit your `.env` file.
- Never share production database credentials.
- Do not use the example JWT secret in production.
- Ask a project maintainer for the appropriate development database access.

---

## Running the Project

The frontend and backend run separately during local development.

### Start the backend

From the `backend/` directory:

```bash
uv run uvicorn app.main:app --reload
```

Backend URL:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### Start the frontend

From the `frontend/` directory:

```bash
python3 -m http.server 5500
```

Frontend URL:

```text
http://localhost:5500
```

Keep both development servers running in separate terminals.

---

## Database Migrations

OpenTrello uses Alembic to manage database schema changes.

After configuring the database:

Apply existing migrations:

```bash
uv run alembic upgrade head
```

Generate a migration after changing SQLAlchemy models:

```bash
uv run alembic revision --autogenerate -m "describe your changes"
```

Apply the new migration:

```bash
uv run alembic upgrade head
```

Check the current migration:

```bash
uv run alembic current
```

**Important:** Commit migration files with the code changes that require them. Do not modify the production database schema manually.

---

## Development Workflow

We use Git and GitHub to collaborate.

Every feature, bug fix, or improvement should be developed in a separate branch and submitted through a Pull Request.

### Step 1: Get the latest code

Before starting new work:

```bash
git switch main
git pull origin main
```

### Step 2: Create a feature branch

Create a new branch based on the task.

```bash
git switch -c feature/board-creation
```

Branch naming examples:

```text
feature/user-authentication
feature/board-creation
feature/issue-management

fix/login-validation
fix/database-connection

docs/update-readme
refactor/auth-service
```

### Step 3: Make your changes

Work only on the assigned feature or issue.

Before committing:

```bash
git status
```

Review your changes:

```bash
git diff
```

### Step 4: Run tests

From the backend directory:

```bash
uv run pytest
```

Make sure your changes do not break existing functionality.

### Step 5: Commit your changes

Stage the relevant files:

```bash
git add .
```

Create a meaningful commit:

```bash
git commit -m "feat: add board creation endpoint"
```

### Step 6: Push your branch

```bash
git push -u origin feature/board-creation
```

### Step 7: Create a Pull Request

Open the repository on GitHub.

1. Navigate to the Pull Requests tab.
2. Click New Pull Request.
3. Select `main` as the base branch.
4. Select your feature branch as the compare branch.
5. Add a clear title and description.
6. Link the related issue.
7. Submit the Pull Request.

### Step 8: Review and merge

- Maintainers review the submitted code.
- Reviewers may request changes.
- Contributors should resolve review comments.
- Once approved and required checks pass, a maintainer merges the PR.
- Delete the feature branch after merging.

---

## Branch and Commit Guidelines

### Branch naming

Use lowercase names with hyphens.

| Type | Example |
|---|---|
| Feature | `feature/user-authentication` |
| Bug fix | `fix/login-error` |
| Documentation | `docs/api-documentation` |
| Refactoring | `refactor/database-models` |
| Tests | `test/authentication` |

### Commit message convention

Use clear and descriptive commit messages.

Format:

```text
type: short description
```

Examples:

```text
feat: add user registration API

fix: handle invalid login credentials

docs: update installation instructions

test: add authentication tests

refactor: simplify database session handling

style: improve login page layout
```

Commit types:

| Type | Purpose |
|---|---|
| `feat` | New feature |
| `fix` | Bug fix |
| `docs` | Documentation |
| `test` | Tests |
| `refactor` | Code restructuring |
| `style` | Formatting or UI styling |
| `chore` | Maintenance tasks |

---

## Pull Request Process

Every Pull Request should be focused, understandable, and reviewable.

### Before creating a PR

- [ ] My branch is up to date with `main`.
- [ ] My changes are related to the assigned issue.
- [ ] I have tested my changes.
- [ ] I have not committed `.env` or other secrets.
- [ ] I have added or updated tests where appropriate.
- [ ] I have updated database migrations if required.
- [ ] I have checked my code for unnecessary changes.

### Pull Request description template

Use the following format when opening a PR:

```markdown
## Summary

Briefly explain what this PR does.

## Related Issue

Closes #issue_number

## Changes Made

- Added ...
- Updated ...
- Fixed ...

## Screenshots (if applicable)

Add screenshots for frontend changes.

## Testing

- [ ] Tests pass
- [ ] Manually tested
- [ ] No existing functionality broken

## Checklist

- [ ] Code follows project guidelines
- [ ] No secrets or environment files committed
- [ ] Documentation updated if required
- [ ] Database migration added if required
```

### Review guidelines

Reviewers should check:

1. Does the PR solve the intended issue?
2. Is the code readable and maintainable?
3. Are there security or validation problems?
4. Are database changes safe?
5. Are tests included where appropriate?
6. Does the change break existing functionality?

Avoid approving your own changes when another reviewer is available.

---

## Code Guidelines

To keep the codebase consistent:

### Python

- Follow PEP 8 conventions.
- Use meaningful variable and function names.
- Prefer small, reusable functions.
- Use Pydantic schemas for API validation.
- Keep route handlers focused on HTTP concerns.
- Put reusable business logic in services.
- Handle exceptions properly.
- Avoid unnecessary abstractions.

### JavaScript

- Use `const` by default and `let` when reassignment is required.
- Use meaningful function and variable names.
- Use `async/await` for asynchronous API calls.
- Keep API communication in reusable functions.
- Handle API errors and loading states.
- Avoid duplicating frontend logic.

### Database

- Use SQLAlchemy models.
- Use Alembic for schema migrations.
- Define appropriate foreign keys and constraints.
- Add indexes for frequently queried columns.
- Never store plain-text passwords.

---

## Testing

We use Pytest for backend testing.

Run the complete test suite:

```bash
uv run pytest
```

Run a specific test file:

```bash
uv run pytest tests/test_auth.py
```

Run with detailed output:

```bash
uv run pytest -v
```

Contributors should add tests for new functionality and bug fixes where appropriate.

Tests should use an isolated test database and must not modify shared development or production data.

---

## Security

Security is a shared responsibility.

- Never commit API keys, passwords, or database credentials.
- Never store plain-text passwords.
- Validate incoming request data.
- Enforce authentication and authorization on protected endpoints.
- Verify organization and board membership before allowing access.
- Avoid exposing sensitive user information in API responses.
- Report security vulnerabilities privately to the maintainers rather than publishing exploit details in an issue.

---

## Contributing

Contributions are welcome!

Whether you are fixing a bug, improving documentation, adding a feature, or suggesting an enhancement, your contributions are appreciated.

### Contribution steps

1. Check existing GitHub Issues before starting work.
2. Discuss major changes with maintainers.
3. Get an issue assigned before working on substantial features.
4. Fork the repository if you are an external contributor.
5. Create a feature branch.
6. Implement and test your changes.
7. Submit a Pull Request.
8. Respond to review feedback.

For trusted project collaborators, work directly from the shared repository using feature branches. Do not push feature work directly to `main`.

Please keep Pull Requests focused. Smaller PRs are easier to review and merge.

---

## License

This project is currently maintained as an open-source collaborative project.

See the repository's `LICENSE` file for the applicable license and usage permissions.

---

**Built collaboratively by the OpenTrello team.**

Happy building and contributing!