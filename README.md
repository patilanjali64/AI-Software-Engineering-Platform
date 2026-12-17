
# AI-Powered Software Engineering Platform

An AI-powered platform designed to help software developers understand, analyze, and improve their code repositories.

The platform aims to integrate Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and automated software engineering workflows to provide intelligent assistance for code understanding, debugging, documentation, and test generation.

## Project Status

🚧 Under Development


## Technology Stack

### Backend
- Python 3.12
- FastAPI
- SQLAlchemy
- Alembic

### Database
- PostgreSQL

### Testing
- Pytest
- HTTPX

### Development Tools
- Visual Studio Code
- Git
- GitHub
- Swagger UI

### Planned AI Technologies
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Embeddings
- Vector Database (pgvector)
- GitHub API Integration


## Implemented Features

- FastAPI backend setup
- PostgreSQL database integration
- SQLAlchemy ORM configuration
- Database migrations using Alembic
- Repository management APIs:
  - Create a repository
  - Retrieve all repositories
  - Retrieve a repository by ID
  - Update repository details
  - Delete a repository
- GitHub repository URL validation
- Duplicate repository URL handling
- Request and response validation using Pydantic
- Automated API testing using Pytest
- Separate test database configuration
- Environment variable configuration



## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/patilanjali64/AI-Software-Engineering-Platform.git
```

### 2. Navigate to the Project

```bash
cd AI-Software-Engineering-Platform
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements-dev.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a template.

Update the database connection URLs with your local PostgreSQL credentials.

### 7. Apply Database Migrations

```bash
alembic upgrade head
```

### 8. Start the Backend Server

```bash
uvicorn backend.main:app --reload
```

### 9. Access the API Documentation

Open:

http://127.0.0.1:8000/docs


## API Endpoints

### System

| Method | Endpoint | Description |
|---|---|---|
| GET | `/system/info` | Get application information |

### Repository Management

| Method | Endpoint | Description |
|---|---|---|
| POST | `/repositories/` | Create a repository |
| GET | `/repositories/` | Retrieve all repositories |
| GET | `/repositories/{repository_id}` | Retrieve a repository by ID |
| PUT | `/repositories/{repository_id}` | Update repository details |
| DELETE | `/repositories/{repository_id}` | Delete a repository |

## Running Tests

Execute the following command from the project root:

```bash
pytest -v
```

## Current Development Progress

- [x] FastAPI backend
- [x] PostgreSQL integration
- [x] Repository CRUD APIs
- [x] Database migrations
- [x] Input validation
- [x] Automated tests
- [x] GitHub repository setup
- [ ] GitHub repository integration
- [ ] Code analysis engine
- [ ] LLM integration
- [ ] RAG implementation
- [ ] Vector search
- [ ] AI-powered code assistance
- [ ] Frontend development


