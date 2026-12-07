"""API tests for user registration and authentication."""

import pytest

from conftest import new_email, register_user, strong_password

pytestmark = [pytest.mark.api, pytest.mark.regression]


def test_users_register_empty_body_returns_422(api):
    """Goal: verify registration input validation.
    Precondition: registration request has an empty body.
    Expected: HTTP 422 with email and password errors."""
    response = api.post("/users/register", data={})

    assert response.status == 422, response.text()

    errors = response.json()

    assert "email" in errors
    assert "password" in errors


def test_register_response_does_not_expose_password(api):
    """Goal: verify registration response never leaks the user's password.
    Precondition: a fresh email and strong random password.
    Expected: HTTP 201 and no 'password' key in the JSON response."""
    response = register_user(api, new_email(), strong_password())

    assert response.status == 201, response.text()
    body = response.json()
    assert "password" not in body, (
        f"the response returns the password field: {body.get('password')!r}"
    )


def test_login_with_own_account_returns_bearer_token(api, test_user):
    """Goal: verify POST /users/login returns a bearer token for a registered user.
    Precondition: a fresh user account created by the test_user fixture.
    Expected: HTTP 200, token_type 'bearer', and a non-empty access_token."""
    response = api.post(
        "/users/login",
        data={
            "email": test_user["email"],
            "password": test_user["password"],
        },
    )

    assert response.status == 200, response.text()
    body = response.json()
    assert body["token_type"] == "bearer"
    assert isinstance(body["access_token"], str) and body["access_token"]


def test_users_me_with_token_returns_own_profile(
    api, auth_headers, test_user
):
    """Goal: verify authenticated user profile access.
    Precondition: a registered user and valid bearer token.
    Expected: HTTP 200 and matching email address."""
    response = api.get(
        "/users/me",
        headers=auth_headers,
    )

    assert response.status == 200, response.text()

    body = response.json()

    assert body["email"] == test_user["email"]
