# Job Tracker Full-Stack (Sample / Demo)

A small sample/demo full-stack project for learning how a web frontend, a Python API and a database fit together. It tracks job applications (company, role, status, applied date and notes). This is a learning demo, not a production service: there is no authentication, and it is intended to run locally.

## Architecture

```text
Browser
  |
  |  frontend/index.html  (plain HTML/CSS/JavaScript, fetch API)
  v
Flask API  (backend/app.py)
  |  JSON REST endpoints under /api/jobs
  v
SQLite database  (jobs.db, created automatically on first run)
```

- **Frontend:** `frontend/index.html` - a simple single-page UI to list, add, update status and delete applications. Flask also serves it at `/` for convenience.
- **Backend:** `backend/app.py` - a Python Flask API with SQLite storage and CRUD endpoints.
- **Database:** SQLite via Python's built-in `sqlite3` module; the `jobs` table is created automatically.
- **Tests:** `tests/test_app.py` - basic API tests using Flask's test client and a temporary database.

## Project structure

```text
job-tracker-fullstack/
|-- README.md
|-- requirements.txt
|-- backend/
|   `-- app.py
|-- frontend/
|   `-- index.html
`-- tests/
    `-- test_app.py
```

## API endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/api/health` | Health check |
| GET | `/api/jobs` | List all job applications |
| POST | `/api/jobs` | Create an application (`company` and `role` required) |
| GET | `/api/jobs/<id>` | Get one application |
| PUT | `/api/jobs/<id>` | Update an application |
| DELETE | `/api/jobs/<id>` | Delete an application |

Example create request:

```bash
curl -X POST http://127.0.0.1:5000/api/jobs -H "Content-Type: application/json" -d '{"company": "Example Co", "role": "Software Engineer", "status": "Applied"}'
```

## How to run locally

```bash
cd job-tracker-fullstack
pip install -r requirements.txt
python backend/app.py
```

Then open http://127.0.0.1:5000/ in a browser.

## How to run the tests

```bash
cd job-tracker-fullstack
pip install -r requirements.txt
python -m pytest tests/ -v
```

## Learning goals / future improvements

- Practise REST API design, CRUD operations and SQL
- Connect a frontend to a backend with `fetch`
- Possible next steps: user accounts, input validation, search/filter, deployment
