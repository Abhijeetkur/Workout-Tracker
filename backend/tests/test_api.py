"""
Unit tests for the Workout Tracker API.
Tests authentication, exercise listing, workout CRUD, and reports.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app
from app.seed import seed_exercises

# Test database setup
TEST_DATABASE_URL = "sqlite:///./test_workout_tracker.db"
test_engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_database():
    """Create fresh tables for each test."""
    Base.metadata.create_all(bind=test_engine)

    # Seed exercises
    db = TestSessionLocal()
    seed_exercises(db)
    db.close()

    yield

    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def auth_headers(client):
    """Create a test user and return auth headers."""
    client.post("/api/auth/signup", json={
        "email": "test@example.com",
        "username": "testuser",
        "password": "password123",
    })
    response = client.post("/api/auth/login", json={
        "email": "test@example.com",
        "password": "password123",
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


# ─── Auth Tests ─────────────────────────────────────────────────

class TestAuth:
    def test_signup_success(self, client):
        response = client.post("/api/auth/signup", json={
            "email": "new@example.com",
            "username": "newuser",
            "password": "password123",
        })
        assert response.status_code == 201
        data = response.json()
        assert data["email"] == "new@example.com"
        assert data["username"] == "newuser"
        assert "id" in data

    def test_signup_duplicate_email(self, client):
        client.post("/api/auth/signup", json={
            "email": "dup@example.com",
            "username": "user1",
            "password": "password123",
        })
        response = client.post("/api/auth/signup", json={
            "email": "dup@example.com",
            "username": "user2",
            "password": "password123",
        })
        assert response.status_code == 400
        assert "Email already registered" in response.json()["detail"]

    def test_signup_duplicate_username(self, client):
        client.post("/api/auth/signup", json={
            "email": "a@example.com",
            "username": "sameuser",
            "password": "password123",
        })
        response = client.post("/api/auth/signup", json={
            "email": "b@example.com",
            "username": "sameuser",
            "password": "password123",
        })
        assert response.status_code == 400
        assert "Username already taken" in response.json()["detail"]

    def test_login_success(self, client):
        client.post("/api/auth/signup", json={
            "email": "login@example.com",
            "username": "loginuser",
            "password": "password123",
        })
        response = client.post("/api/auth/login", json={
            "email": "login@example.com",
            "password": "password123",
        })
        assert response.status_code == 200
        assert "access_token" in response.json()

    def test_login_wrong_password(self, client):
        client.post("/api/auth/signup", json={
            "email": "wrong@example.com",
            "username": "wronguser",
            "password": "password123",
        })
        response = client.post("/api/auth/login", json={
            "email": "wrong@example.com",
            "password": "wrongpassword",
        })
        assert response.status_code == 401

    def test_get_me(self, client, auth_headers):
        response = client.get("/api/auth/me", headers=auth_headers)
        assert response.status_code == 200
        assert response.json()["email"] == "test@example.com"

    def test_get_me_unauthorized(self, client):
        response = client.get("/api/auth/me")
        assert response.status_code == 401


# ─── Exercise Tests ─────────────────────────────────────────────

class TestExercises:
    def test_list_exercises(self, client, auth_headers):
        response = client.get("/api/exercises/", headers=auth_headers)
        assert response.status_code == 200
        exercises = response.json()
        assert len(exercises) > 0
        assert "name" in exercises[0]

    def test_filter_by_category(self, client, auth_headers):
        response = client.get("/api/exercises/?category=cardio", headers=auth_headers)
        assert response.status_code == 200
        for ex in response.json():
            assert ex["category"] == "cardio"

    def test_filter_by_muscle_group(self, client, auth_headers):
        response = client.get("/api/exercises/?muscle_group=chest", headers=auth_headers)
        assert response.status_code == 200
        for ex in response.json():
            assert ex["muscle_group"] == "chest"

    def test_search_exercises(self, client, auth_headers):
        response = client.get("/api/exercises/?search=bench", headers=auth_headers)
        assert response.status_code == 200
        names = [ex["name"].lower() for ex in response.json()]
        assert any("bench" in n for n in names)

    def test_get_exercise_by_id(self, client, auth_headers):
        # First get list
        exercises = client.get("/api/exercises/", headers=auth_headers).json()
        ex_id = exercises[0]["id"]
        response = client.get(f"/api/exercises/{ex_id}", headers=auth_headers)
        assert response.status_code == 200
        assert response.json()["id"] == ex_id

    def test_exercises_unauthorized(self, client):
        response = client.get("/api/exercises/")
        assert response.status_code == 401


# ─── Workout Tests ──────────────────────────────────────────────

class TestWorkouts:
    def _get_exercise_ids(self, client, auth_headers):
        exercises = client.get("/api/exercises/", headers=auth_headers).json()
        return [ex["id"] for ex in exercises[:3]]

    def test_create_workout(self, client, auth_headers):
        ex_ids = self._get_exercise_ids(client, auth_headers)
        response = client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Morning Workout",
            "description": "Full body morning routine",
            "scheduled_at": "2025-01-15T08:00:00",
            "exercises": [
                {"exercise_id": ex_ids[0], "sets": 3, "reps": 12, "weight": 60.0, "order_index": 0},
                {"exercise_id": ex_ids[1], "sets": 4, "reps": 10, "weight": 40.0, "order_index": 1},
            ],
        })
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Morning Workout"
        assert len(data["workout_exercises"]) == 2

    def test_list_workouts(self, client, auth_headers):
        ex_ids = self._get_exercise_ids(client, auth_headers)
        # Create two workouts
        client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Workout A", "exercises": [{"exercise_id": ex_ids[0], "sets": 3, "reps": 10}],
        })
        client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Workout B", "exercises": [{"exercise_id": ex_ids[1], "sets": 4, "reps": 8}],
        })

        response = client.get("/api/workouts/", headers=auth_headers)
        assert response.status_code == 200
        assert len(response.json()) == 2

    def test_get_workout(self, client, auth_headers):
        ex_ids = self._get_exercise_ids(client, auth_headers)
        create_resp = client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Detail Test", "exercises": [{"exercise_id": ex_ids[0], "sets": 3, "reps": 10}],
        })
        wk_id = create_resp.json()["id"]

        response = client.get(f"/api/workouts/{wk_id}", headers=auth_headers)
        assert response.status_code == 200
        assert response.json()["title"] == "Detail Test"

    def test_update_workout(self, client, auth_headers):
        ex_ids = self._get_exercise_ids(client, auth_headers)
        create_resp = client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Original", "exercises": [{"exercise_id": ex_ids[0], "sets": 3, "reps": 10}],
        })
        wk_id = create_resp.json()["id"]

        response = client.put(f"/api/workouts/{wk_id}", headers=auth_headers, json={
            "title": "Updated Title",
            "status": "completed",
            "comments": "Great workout!",
        })
        assert response.status_code == 200
        assert response.json()["title"] == "Updated Title"
        assert response.json()["status"] == "completed"
        assert response.json()["comments"] == "Great workout!"

    def test_delete_workout(self, client, auth_headers):
        ex_ids = self._get_exercise_ids(client, auth_headers)
        create_resp = client.post("/api/workouts/", headers=auth_headers, json={
            "title": "To Delete", "exercises": [{"exercise_id": ex_ids[0], "sets": 3, "reps": 10}],
        })
        wk_id = create_resp.json()["id"]

        response = client.delete(f"/api/workouts/{wk_id}", headers=auth_headers)
        assert response.status_code == 204

        # Verify deleted
        response = client.get(f"/api/workouts/{wk_id}", headers=auth_headers)
        assert response.status_code == 404

    def test_create_workout_invalid_exercise(self, client, auth_headers):
        response = client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Bad Workout",
            "exercises": [{"exercise_id": 99999, "sets": 3, "reps": 10}],
        })
        assert response.status_code == 400

    def test_filter_workouts_by_status(self, client, auth_headers):
        ex_ids = self._get_exercise_ids(client, auth_headers)
        create_resp = client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Pending WK", "exercises": [{"exercise_id": ex_ids[0], "sets": 3, "reps": 10}],
        })
        wk_id = create_resp.json()["id"]
        client.put(f"/api/workouts/{wk_id}", headers=auth_headers, json={"status": "completed"})

        response = client.get("/api/workouts/?status=completed", headers=auth_headers)
        assert response.status_code == 200
        for w in response.json():
            assert w["status"] == "completed"

    def test_workout_isolation(self, client):
        """Ensure users cannot see other users' workouts."""
        # Create user A
        client.post("/api/auth/signup", json={
            "email": "usera@example.com", "username": "usera", "password": "password123",
        })
        token_a = client.post("/api/auth/login", json={
            "email": "usera@example.com", "password": "password123",
        }).json()["access_token"]
        headers_a = {"Authorization": f"Bearer {token_a}"}

        # Create user B
        client.post("/api/auth/signup", json={
            "email": "userb@example.com", "username": "userb", "password": "password123",
        })
        token_b = client.post("/api/auth/login", json={
            "email": "userb@example.com", "password": "password123",
        }).json()["access_token"]
        headers_b = {"Authorization": f"Bearer {token_b}"}

        exercises = client.get("/api/exercises/", headers=headers_a).json()
        ex_id = exercises[0]["id"]

        # User A creates a workout
        create_resp = client.post("/api/workouts/", headers=headers_a, json={
            "title": "User A Workout",
            "exercises": [{"exercise_id": ex_id, "sets": 3, "reps": 10}],
        })
        wk_id = create_resp.json()["id"]

        # User B should NOT see User A's workout
        response = client.get(f"/api/workouts/{wk_id}", headers=headers_b)
        assert response.status_code == 404


# ─── Report Tests ───────────────────────────────────────────────

class TestReports:
    def test_summary_empty(self, client, auth_headers):
        response = client.get("/api/reports/summary", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["total_workouts"] == 0

    def test_summary_with_workouts(self, client, auth_headers):
        exercises = client.get("/api/exercises/", headers=auth_headers).json()
        ex_id = exercises[0]["id"]

        # Create and complete a workout
        create_resp = client.post("/api/workouts/", headers=auth_headers, json={
            "title": "Completed WK",
            "exercises": [{"exercise_id": ex_id, "sets": 3, "reps": 10, "weight": 50.0}],
        })
        wk_id = create_resp.json()["id"]
        client.put(f"/api/workouts/{wk_id}", headers=auth_headers, json={"status": "completed"})

        response = client.get("/api/reports/summary", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["total_workouts"] == 1
        assert data["completed_workouts"] == 1

    def test_progress_report(self, client, auth_headers):
        response = client.get("/api/reports/progress?days=30", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["period"] == "Last 30 days"
        assert "entries" in data

    def test_report_unauthorized(self, client):
        response = client.get("/api/reports/summary")
        assert response.status_code == 401
