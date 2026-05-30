"""Tests for Flask calculator web app. Written BEFORE implementation (TDD)."""

import pytest
import json
import sys
import os


@pytest.fixture
def client():
    """Flask test client fixture."""
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
    from app import app
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestCalculatorRoutes:
    """Test the Flask calculator API endpoints."""

    def test_index_returns_html(self, client):
        """GET / should return the calculator UI."""
        resp = client.get("/")
        assert resp.status_code == 200
        assert resp.content_type.startswith("text/html")

    def test_calculate_add(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "add", "a": 5, "b": 3},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 8

    def test_calculate_subtract(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "subtract", "a": 10, "b": 4},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 6

    def test_calculate_multiply(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "multiply", "a": 6, "b": 7},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 42

    def test_calculate_divide(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "divide", "a": 15, "b": 3},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 5

    def test_calculate_power(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "power", "a": 2, "b": 8},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 256

    def test_calculate_sqrt(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "sqrt", "a": 144, "b": 0},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 12.0

    def test_calculate_percentage(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "percentage", "a": 200, "b": 15},
        )
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["result"] == 30.0

    def test_calculate_divide_by_zero(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "divide", "a": 5, "b": 0},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data
        assert "Kan ikke dele på null" in data["error"]

    def test_calculate_sqrt_negative(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "sqrt", "a": -9, "b": 0},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_calculate_missing_fields(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "add"},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_calculate_invalid_operation(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "invalid_op", "a": 1, "b": 2},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_calculate_invalid_json(self, client):
        resp = client.post(
            "/calculate",
            data="not json",
            content_type="application/json",
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_calculate_non_numeric_values(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "add", "a": "foo", "b": 2},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_calculate_power_negative_base_fractional_exponent(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "power", "a": -4, "b": 0.5},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data
        assert "reelt tall" in data["error"]

    def test_calculate_power_overflow(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "power", "a": 10, "b": 1000},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data
        assert "for stort" in data["error"]

    def test_calculate_nan_input(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "add", "a": "nan", "b": 5},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_calculate_inf_input(self, client):
        resp = client.post(
            "/calculate",
            json={"operation": "add", "a": "inf", "b": 5},
        )
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

