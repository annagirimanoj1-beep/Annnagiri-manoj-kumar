"""Sample/demo Job Tracker API.

A small Flask + SQLite REST API for learning purposes.
Not production-ready: no authentication, local use only.
"""

import os
import sqlite3

from flask import Flask, g, jsonify, request, send_from_directory

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

app = Flask(__name__)
app.config["DATABASE"] = os.environ.get(
    "JOB_TRACKER_DB", os.path.join(BASE_DIR, "jobs.db")
)

FIELDS = ["company", "role", "status", "applied_date", "notes"]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exception=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Applied',
            applied_date TEXT,
            notes TEXT
        )
        """
    )
    db.commit()


with app.app_context():
    init_db()


def row_to_job(row):
    return {key: row[key] for key in row.keys()}


@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "demo": True})


@app.route("/api/jobs", methods=["GET"])
def list_jobs():
    rows = get_db().execute(
        "SELECT * FROM jobs ORDER BY id DESC"
    ).fetchall()
    return jsonify([row_to_job(row) for row in rows])


@app.route("/api/jobs", methods=["POST"])
def create_job():
    data = request.get_json(silent=True) or {}
    company = (data.get("company") or "").strip()
    role = (data.get("role") or "").strip()
    if not company or not role:
        return jsonify({"error": "company and role are required"}), 400
    db = get_db()
    cursor = db.execute(
        "INSERT INTO jobs (company, role, status, applied_date, notes) "
        "VALUES (?, ?, ?, ?, ?)",
        (
            company,
            role,
            data.get("status") or "Applied",
            data.get("applied_date"),
            data.get("notes"),
        ),
    )
    db.commit()
    row = db.execute(
        "SELECT * FROM jobs WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()
    return jsonify(row_to_job(row)), 201


@app.route("/api/jobs/<int:job_id>", methods=["GET"])
def get_job(job_id):
    row = get_db().execute(
        "SELECT * FROM jobs WHERE id = ?", (job_id,)
    ).fetchone()
    if row is None:
        return jsonify({"error": "job not found"}), 404
    return jsonify(row_to_job(row))


@app.route("/api/jobs/<int:job_id>", methods=["PUT"])
def update_job(job_id):
    db = get_db()
    row = db.execute(
        "SELECT * FROM jobs WHERE id = ?", (job_id,)
    ).fetchone()
    if row is None:
        return jsonify({"error": "job not found"}), 404
    data = request.get_json(silent=True) or {}
    values = {field: data.get(field, row[field]) for field in FIELDS}
    db.execute(
        "UPDATE jobs SET company = ?, role = ?, status = ?, "
        "applied_date = ?, notes = ? WHERE id = ?",
        (
            values["company"],
            values["role"],
            values["status"],
            values["applied_date"],
            values["notes"],
            job_id,
        ),
    )
    db.commit()
    updated = db.execute(
        "SELECT * FROM jobs WHERE id = ?", (job_id,)
    ).fetchone()
    return jsonify(row_to_job(updated))


@app.route("/api/jobs/<int:job_id>", methods=["DELETE"])
def delete_job(job_id):
    db = get_db()
    cursor = db.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
    db.commit()
    if cursor.rowcount == 0:
        return jsonify({"error": "job not found"}), 404
    return jsonify({"deleted": job_id})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
