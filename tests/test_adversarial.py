"""Adversarial tests for the calculator backend and API, exploring extreme inputs, errors, and boundary conditions."""

import pytest
import sys
import os
import math

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from calculator import CalculatorError, power, sqrt
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


class TestAdversarialBackend:
    """Backend-focused adversarial tests."""

    def test_power_overflow_handled(self):
        """Testing that huge exponent power calculation raises CalculatorError instead of OverflowError."""
        with pytest.raises(CalculatorError, match="Resultatet er for stort"):
            power(10.0, 1000)

    def test_power_complex_result(self):
        """Testing that negative base with fractional exponent raises CalculatorError."""
        with pytest.raises(CalculatorError, match="Resultatet er ikke et reelt tall"):
            power(-2.0, 0.5)


class TestAdversarialAPI:
    """API-focused adversarial tests checking that 500 errors are prevented and clean 400 is returned."""

    def test_api_power_overflow_should_return_400(self, client):
        """API should return 400 instead of 500 when OverflowError is raised."""
        resp = client.post("/calculate", json={"operation": "power", "a": 10.0, "b": 1000})
        # CURRENTLY: Returns 500
        # SHOULD BE: 400
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_api_complex_result_should_return_400(self, client):
        """API should return 400 instead of 500 when operation returns a complex number."""
        resp = client.post("/calculate", json={"operation": "power", "a": -2.0, "b": 0.5})
        # CURRENTLY: Returns 500
        # SHOULD BE: 400
        assert resp.status_code == 400
        data = resp.get_json()
        assert "error" in data

    def test_api_inf_and_nan_inputs(self, client):
        """API should handle inf and nan float inputs gracefully or reject them."""
        # Check inf
        resp1 = client.post("/calculate", json={"operation": "add", "a": "inf", "b": 3})
        assert resp1.status_code in (200, 400)
        
        # Check nan
        resp2 = client.post("/calculate", json={"operation": "add", "a": "nan", "b": 3})
        assert resp2.status_code in (200, 400)
