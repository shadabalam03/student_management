# Student Management API

A complete, clean-architecture REST API built using FastAPI, SQLAlchemy, and PostgreSQL. It features JWT-based authentication and separates concerns into clear abstraction layers: database models, validation schemas, data access repositories, business services, and API controllers.

## Project Structure

```
student_management/
├── app/
│   ├── main.py                  # FastAPI app entrypoint
│   ├── config.py                # Configuration loading
│   ├── db/
│   │   ├── base.py              # Declarative base class
│   │   └── session.py           # Engine & Session local generator
│   ├── models/
│   │   ├── student.py           # Student database model
│   │   ├── course.py            # Course database model
│   │   └── enrollment.py        # Enrollment database model
│   ├── schemas/
│   │   ├── student.py           # Student validation & responses
│   │   ├── course.py            # Course validation & responses
│   │   └── enrollment.py        # Enrollment validation & responses
│   ├── repositories/
│   │   ├── student_repo.py      # Student SQL/ORM database actions
│   │   ├── course_repo.py       # Course SQL/ORM database actions
│   │   └── enrollment_repo.py   # Enrollment SQL/ORM database actions
│   ├── services/
│   │   ├── student_service.py   # Student business logic & password hashing
│   │   ├── course_service.py    # Course business validations
│   │   └── enrollment_service.py# Registration business rules & constraints
│   ├── routers/
│   │   ├── auth.py              # Login controller returning JWT
│   │   ├── students.py          # Student CRUD endpoints
│   │   ├── courses.py           # Course CRUD endpoints
│   │   └── enrollments.py       # Enrollment CRUD endpoints
│   └── utils/
│       ├── auth.py              # JWT generation, token parsing dependencies
│       └── exceptions.py        # Custom exceptions and global HTTP handlers
├── tests/
│   ├── conftest.py              # Pytest configuration & database fixtures
│   ├── test_students.py         # Registration and login test suite
│   ├── test_courses.py          # Course CRUD test suite
│   └── test_enrollments.py      # Registration workflow test suite
├── Dockerfile                   # Docker build manifest
├── docker-compose.yml           # Database & App container services Orchestration
├── requirements.txt             # Pinned package requirements
└── README.md                    # Project information & instructions
```

## Getting Started

### Local Setup
1. **Clone the repository** and navigate to the project directory.
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Configure environment variables**:
   Create a `.env` file from the template:
   ```bash
   copy .env.example .env
   ```
   Modify database connection settings if necessary.

4. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```
   Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser to view the interactive Swagger documentation.

---

### Docker Deployment
Start the app and a postgres instance in container space:
```bash
docker-compose up --build -d
```

---

## Testing
Execute integration tests using pytest:
```bash
pytest
```
