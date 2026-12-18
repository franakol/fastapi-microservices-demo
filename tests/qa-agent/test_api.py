"""
QA Persona v2 -- auto-generated tests
Service: user-service
Suite:   api
Source:  test_strategy/plans/user-service__api.json
Generated: 2025-05-18T12:00:00Z
"""

import os
import uuid
import pytest
import requests

BASE_URL = os.environ["USER_SERVICE_URL"].rstrip("/")


def test_user_service_api_001():
    """Verify registering a new user creates a user profile and returns 201 or 200.

    test_id: user_service__api__001
    target: POST /users
    requirement_id: no requirement
    ac_ids: none
    """
    unique_id = uuid.uuid4().hex[:8]
    payload = {
        "email": f"test_{unique_id}@example.com",
        "username": f"user_{unique_id}",
        "full_name": "Test User",
        "password": "TestPassword123!",
    }
    resp = requests.post(f"{BASE_URL}/users", json=payload, timeout=10)
    assert resp.status_code in (200, 201)
    data = resp.json()
    assert "id" in data
    assert data["email"] == payload["email"]
    assert data["username"] == payload["username"]
    assert "hashed_password" not in data


def test_user_service_api_002():
    """Verify login with valid credentials returns a bearer access token.

    test_id: user_service__api__002
    target: POST /users/login
    requirement_id: no requirement
    ac_ids: none
    """
    unique_id = uuid.uuid4().hex[:8]
    user_payload = {
        "email": f"test_{unique_id}@example.com",
        "username": f"user_{unique_id}",
        "full_name": "Test User",
        "password": "TestPassword123!",
    }
    reg_resp = requests.post(f"{BASE_URL}/users", json=user_payload, timeout=10)
    assert reg_resp.status_code in (200, 201)

    login_payload = {
        "email": user_payload["email"],
        "password": user_payload["password"],
    }
    resp = requests.post(f"{BASE_URL}/users/login", json=login_payload, timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert data.get("token_type", "").lower() == "bearer"


def test_user_service_api_002_negative_invalid_credentials():
    """Verify login with incorrect password returns 401 Unauthorized.

    test_id: user_service__api__002_negative_invalid_credentials
    target: POST /users/login
    requirement_id: no requirement
    ac_ids: none
    """
    unique_id = uuid.uuid4().hex[:8]
    user_payload = {
        "email": f"test_{unique_id}@example.com",
        "username": f"user_{unique_id}",
        "full_name": "Test User",
        "password": "TestPassword123!",
    }
    reg_resp = requests.post(f"{BASE_URL}/users", json=user_payload, timeout=10)
    assert reg_resp.status_code in (200, 201)

    login_payload = {
        "email": user_payload["email"],
        "password": "IncorrectPassword999!",
    }
    resp = requests.post(f"{BASE_URL}/users/login", json=login_payload, timeout=10)
    assert resp.status_code == 401


def test_user_service_api_003():
    """Verify GET /users/me returns authenticated user details with valid token.

    test_id: user_service__api__003
    target: GET /users/me
    requirement_id: no requirement
    ac_ids: none
    """
    unique_id = uuid.uuid4().hex[:8]
    user_payload = {
        "email": f"test_{unique_id}@example.com",
        "username": f"user_{unique_id}",
        "full_name": "Test User",
        "password": "TestPassword123!",
    }
    reg_resp = requests.post(f"{BASE_URL}/users", json=user_payload, timeout=10)
    assert reg_resp.status_code in (200, 201)

    login_payload = {
        "email": user_payload["email"],
        "password": user_payload["password"],
    }
    login_resp = requests.post(f"{BASE_URL}/users/login", json=login_payload, timeout=10)
    assert login_resp.status_code == 200
    token = login_resp.json().get("access_token", "")

    headers = {"Authorization": f"Bearer {token}"}
    resp = requests.get(f"{BASE_URL}/users/me", headers=headers, timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert data["email"] == user_payload["email"]
    assert data["username"] == user_payload["username"]


def test_user_service_api_004():
    """Verify GET /users/{user_id} retrieves profile details for an existing user.

    test_id: user_service__api__004
    target: GET /users/{user_id}
    requirement_id: no requirement
    ac_ids: none
    """
    unique_id = uuid.uuid4().hex[:8]
    user_payload = {
        "email": f"test_{unique_id}@example.com",
        "username": f"user_{unique_id}",
        "full_name": "Test User",
        "password": "TestPassword123!",
    }
    reg_resp = requests.post(f"{BASE_URL}/users", json=user_payload, timeout=10)
    assert reg_resp.status_code in (200, 201)
    user_id = reg_resp.json()["id"]

    resp = requests.get(f"{BASE_URL}/users/{user_id}", timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == user_id
    assert data["email"] == user_payload["email"]


def test_user_service_api_005():
    """Verify GET /users returns a paginated list of users.

    test_id: user_service__api__005
    target: GET /users
    requirement_id: no requirement
    ac_ids: none
    """
    resp = requests.get(f"{BASE_URL}/users?skip=0&limit=10", timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, list)


def test_user_service_api_006():
    """Verify GET /health returns 200 with healthy status and service identifier.

    test_id: user_service__api__006
    target: GET /health
    requirement_id: no requirement
    ac_ids: none
    """
    resp = requests.get(f"{BASE_URL}/health", timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert data.get("status") == "healthy"
    assert data.get("service") == "user-service"


def test_user_service_api_008():
    """Verify HTTP middleware contract attaches X-Process-Time response header.

    test_id: user-service__api__008
    target: MIDDLEWARE http
    requirement_id: no requirement
    ac_ids: none
    """
    resp = requests.get(f"{BASE_URL}/health", timeout=10)
    assert resp.status_code == 200
    headers_lower = {k.lower(): v for k, v in resp.headers.items()}
    assert "x-process-time" in headers_lower
    process_time_val = float(headers_lower["x-process-time"])
    assert process_time_val >= 0.0
