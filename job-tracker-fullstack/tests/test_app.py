"""Basic tests for the sample/demo Job Tracker API."""

import os
import sys

import pytest

sys.path.insert(
    0,
    os.path.join(os.path.dirname(__file__), "..", "backend"),
)

import app as job_app  # noqa: E402


@pytest.fixture()
def client(tmp_path):
    job_app.app.config["TESTING"] = True
    job_app.app.config["DATABASE"] = str(tmp_path / "test_jobs.db")
    with job_app.app.app_context():
        job_app.init_db()
    with job_app.app.test_client() as test_client:
        yield test_client


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_create_list_update_delete_job(client):
    created = client.post(
        "/api/jobs",
        json={"company": "Example Co", "role": "Software Engineer"},
    )
    assert created.status_code == 201
    job = created.get_json()
    assert job["company"] == "Example Co"
    assert job["status"] == "Applied"

    listed = client.get("/api/jobs")
    assert listed.status_code == 200
    assert len(listed.get_json()) == 1

    updated = client.put(
        "/api/jobs/" + str(job["id"]),
        json={"status": "Interview"},
    )
    assert updated.status_code == 200
    assert updated.get_json()["status"] == "Interview"

    deleted = client.delete("/api/jobs/" + str(job["id"]))
    assert deleted.status_code == 200
    assert client.get("/api/jobs").get_json() == []


def test_create_job_requires_company_and_role(client):
    response = client.post("/api/jobs", json={"company": "Example Co"})
    assert response.status_code == 400
