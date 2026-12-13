"""Browser tests for the advanced calculator."""

import uuid

import pytest
from playwright.sync_api import expect


@pytest.fixture
def advanced_dashboard(page, fastapi_server):
    base_url = fastapi_server.rstrip("/")
    username = "user" + uuid.uuid4().hex[:10]
    password = "SecurePass123!"

    response = page.request.post(
        f"{base_url}/auth/register",
        data={
            "first_name": "Test",
            "last_name": "Student",
            "username": username,
            "email": f"{username}@example.com",
            "password": password,
            "confirm_password": password,
        },
    )
    assert response.ok, response.text()

    page.goto(f"{base_url}/login")
    page.locator("#username").fill(username)
    page.locator("#password").fill(password)
    page.locator("#loginForm button[type=submit]").click()

    page.wait_for_url("**/dashboard", timeout=15000)
    expect(page.locator("#calcType")).to_be_visible()

    return page


@pytest.mark.parametrize(
    "operation,inputs,expected",
    [
        ("exponentiation", "2,3", "8"),
        ("modulus", "17,5", "2"),
    ],
)
def test_advanced_calculation_ui(
    advanced_dashboard, operation, inputs, expected
):
    page = advanced_dashboard

    page.locator("#calcType").select_option(operation)
    page.locator("#calcInputs").fill(inputs)
    page.locator("#calculationForm button[type=submit]").click()

    row = page.locator("#calculationsTable tr").filter(
        has_text=operation
    )

    expect(row.first).to_be_visible(timeout=10000)
    expect(row.first.get_by_text(expected, exact=True)).to_be_visible()

    page.reload()

    expect(row.first).to_be_visible(timeout=10000)


@pytest.mark.parametrize(
    "operation,inputs,message",
    [
        ("modulus", "10,0", "Modulus by zero"),
        ("exponentiation", "2,3,4", "exactly two"),
        ("modulus", "1,2,3", "exactly two"),
        ("exponentiation", "0,-1", "Invalid"),
    ],
)
def test_advanced_invalid_ui(
    advanced_dashboard, operation, inputs, message
):
    page = advanced_dashboard

    page.locator("#calcType").select_option(operation)
    page.locator("#calcInputs").fill(inputs)
    page.locator("#calculationForm button[type=submit]").click()

    expect(page.locator("#errorMessage")).to_contain_text(message)
