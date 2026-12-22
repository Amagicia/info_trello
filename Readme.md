# OpenTrello 🚀
### Open-Source Project Management & Collaboration Platform

OpenTrello is an open-source project management platform inspired by Trello. It enables individuals and teams to organize projects, manage tasks, and collaborate through interactive Kanban boards.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core language |
| FastAPI | Backend APIs |
| MySQL | Primary database |
| SQLAlchemy | ORM |
| MongoDB | Activity history |
| Redis | Caching and real-time messaging |
| HTML, CSS, JavaScript | Frontend |
| Tailwind CSS | UI styling |

---

# ⭐ Core Features

## 1. Authentication & User Management
- User registration and login.
- JWT authentication.
- Access and refresh tokens.
- User profiles.
- Password reset.
- Role-based access control.

## 2. Workspace & Team Management
- Create and manage workspaces.
- Invite team members.
- Manage member roles and permissions.
- Multiple workspaces per user.
- Workspace-level collaboration.

## 3. Kanban Board Management
- Create and manage boards.
- Create, update and reorder lists.
- Public and private boards.
- Board member management.
- Drag-and-drop list organization.

## 4. Task & Card Management
- Create, update and delete task cards.
- Move cards between lists.
- Assign tasks to team members.
- Set priorities and due dates.
- Add labels, comments and checklists.
- Track task completion.

## 5. Real-Time Collaboration & Activity Tracking
- Live board updates using WebSockets.
- Real-time card movement.
- Activity history.
- Member notifications.
- Redis Pub/Sub integration.
- MongoDB-based activity storage.

---

# 🏗️ Project Architecture

```text
OpenTrello/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── repositories/
│   │   ├── database/
│   │   └── main.py
│   ├── alembic/
│   └── requirements.txt
│
├── frontend/
│   ├── components/
│   ├── pages/
│   ├── services/
│   ├── styles/
│   └── index.html
│
├── docs/
│   ├── API.md
│   ├── DATABASE.md
│   └── CONTRIBUTING.md
│
├── .gitignore
├── LICENSE
└── README.md
```

# 🗄️ Database Structure

### MySQL (Primary Database)

| Table | Purpose |
|---|---|
| users | User accounts |
| workspaces | Workspace details |
| workspace_members | Workspace membership |
| boards | Project boards |
| board_members | Board membership |
| lists | Kanban lists |
| cards | Tasks |
| card_members | Task assignments |
| comments | Task discussions |
| labels | Task labels |
| checklists | Task checklists |

### MongoDB

- `activities`: User and board activity history.
- `notifications`: Notification event history.

### Redis

- Board caching.
- API rate limiting.
- WebSocket Pub/Sub.
- Temporary session and presence data.

---

# 🔗 Major API Endpoints

Base URL: `/api/v1`

| Module | Endpoints |
|---|---|
| Auth | `/auth/register`, `/auth/login`, `/auth/refresh`, `/auth/me` |
| Workspaces | `/workspaces`, `/workspaces/{id}/members` |
| Boards | `/boards`, `/boards/{id}`, `/boards/{id}/members` |
| Lists | `/boards/{id}/lists`, `/lists/{id}` |
| Cards | `/lists/{id}/cards`, `/cards/{id}`, `/cards/{id}/move` |
| Collaboration | `/cards/{id}/comments`, `/boards/{id}/activity` |

### WebSocket

`/ws/boards/{board_id}`

Supports real-time board and card updates.

---

# 🗺️ Development Roadmap

- [ ] Phase 1: Backend and database setup.
- [ ] Phase 2: Authentication and user management.
- [ ] Phase 3: Workspace and team management.
- [ ] Phase 4: Board and list management.
- [ ] Phase 5: Task and card management.
- [ ] Phase 6: Real-time collaboration.
- [ ] Phase 7: Testing and deployment.

---

# 🤝 Contributing

OpenTrello welcomes open-source contributors!

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Write and run relevant tests.
5. Submit a Pull Request.

We welcome contributions in backend development, frontend development, database design, testing and documentation.

**Let's build better project management tools together.**

# 📄 License

Licensed under the MIT License.