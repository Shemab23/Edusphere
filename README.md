# 🧠 Core Idea

You are building a **modular education platform backend**:

* Schools host courses
* Instructors teach across multiple schools
* Students enroll in courses
* Sessions handle authentication

👉 Design principle:

* **Models = structure**
* **Services = DB access**
* **Controllers = business logic**
* **Routers = HTTP layer**

---

# 🗄️ Tables (Why they exist)

* **Instructor** → teachers (multi-school support)
* **Student** → learners
* **School** → organizations hosting content
* **Course** → learning units under a school + instructor
* **Takes** → enrollment (student ↔ course)
* **UserSession** → authentication (token-based)
* **school_instructors (assoc)** → many-to-many (school ↔ instructor)

---

# ⚙️ Technologies (Backend)

* **FastAPI** → API framework (fast, typed)
* **SQLAlchemy (ORM)** → DB abstraction
* **PostgreSQL (psql)** → database
* **Pydantic** → validation (later step)
* **Passlib + bcrypt** → password hashing
* **python-jose** → (optional later: JWT)
* **nanoid** → ID + token generation
* **Uvicorn** → ASGI server

---

# 📁 Folder Structure (with intent)

```
backend/
└── app/
    ├── controllers/
    ├── services/
    ├── models/
    ├── routers/
    ├── database/
    ├── middleware/
    ├── core/
    └── main.py
```

---

## 📁 database/

* `connection.py` → creates DB engine + session
* `base.py` → SQLAlchemy Base (shared metadata)

👉 Reason: centralize DB setup, avoid duplication

---

## 📁 models/

* `instructor.py` → Instructor table
* `student.py` → Student table
* `school.py` → School table
* `course.py` → Course table
* `takes.py` → enrollment table
* `session.py` → session/token table
* `associations.py` → many-to-many tables
* `__init__.py` → imports all models (REQUIRED for SQLAlchemy)

👉 Reason: define schema + relationships only

---

## 📁 services/

* `*_service.py` → direct DB queries per model

Example:

* `instructor_service.py` → CRUD instructors
* `student_service.py` → CRUD students

👉 Reason: isolate database logic (no business logic here)

---

## 📁 controllers/

* `*_controller.py` → business rules

Examples:

* register user
* check duplicates
* hash passwords
* combine multiple services

👉 Reason: orchestrate logic cleanly

---

## 📁 routers/

* `*_router.py` → API endpoints

Examples:

* `/auth/register`
* `/courses/`
* `/schools/`

👉 Reason: connect HTTP → controller

---

## 📁 middleware/

* (future) auth guards, request interceptors

👉 Reason: reusable request-level logic (auth, logging)

---

## 📁 core/

* `config.py` → environment variables (.env)

👉 Reason: central config (DB URL, secrets)

---

## 📄 main.py

* creates FastAPI app
* registers routers
* runs `Base.metadata.create_all()`

👉 Reason: app entry point

---

# ▶️ Running the Project

## 1. Create environment (conda)

```bash
conda create -n edusphare python=3.11
conda activate edusphare
```

👉 Python 3.11 is safest with your dependencies

---

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Setup `.env`

Example:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=edusphere_db
DB_USER=celine
DB_PASSWORD=celine123
```

⚠️ This **WILL change per user**:

* username
* password
* db name
* port (sometimes)

---

## 4. Ensure PostgreSQL

* database exists (`edusphere_db`)
* user has permissions
* port is open (default: 5432)

---

## 5. Run server

```bash
python run.py
```

OR

```bash
uvicorn app.main:app --reload --port 8080
```

---

## 6. Test API

Open:

```
http://localhost:8080/docs
```
