"""
QA Persona v2 -- auto-generated tests
Service: user-service
Suite:   unit
Source:  test_strategy/plans/user-service__unit.json
Generated: 2025-02-18T12:00:00Z
"""
import pytest
from pydantic import ValidationError

from app.auth import (
    create_access_token,
    get_password_hash,
    verify_password,
    verify_token,
)
from app.schemas import UserCreate


def test_user_service_unit_001():
    """Verify password hashing and verification in auth module.

    test_id: user_service__unit__001
    target: app.auth.get_password_hash
    requirement_id: no requirement
    ac_ids: none
    """
    password = "testpassword123"
    hashed = get_password_hash(password)

    assert isinstance(hashed, str)
    assert hashed != password
    assert len(hashed) > 0
    assert verify_password(password, hashed) is True
    assert verify_password("incorrectpassword", hashed) is False


def test_user_service_unit_002():
    """Verify create_access_token encodes JWT with payload and expiry.

    test_id: user_service__unit__002
    target: app.auth.create_access_token
    requirement_id: no requirement
    ac_ids: none
    """
    token = create_access_token(data={"sub": "42"})

    assert isinstance(token, str)
    assert len(token) > 0

    payload = verify_token(token)
    assert payload is not None
    assert payload.get("sub") == "42"


def test_user_service_unit_003():
    """Validate UserCreate rejects passwords shorter than 8 characters.

    test_id: user_service__unit__003
    target: UserCreate
    requirement_id: no requirement
    ac_ids: none
    """
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(
            email="test@example.com",
            username="testuser",
            full_name="Test User",
            password="short",
        )

    errors = exc_info.value.errors()
    error_fields = [loc for err in errors for loc in err.get("loc", ())]
    assert "password" in error_fields

    valid_user = UserCreate(
        email="test@example.com",
        username="testuser",
        full_name="Test User",
        password="validpassword123",
    )
    assert valid_user.password == "validpassword123"
