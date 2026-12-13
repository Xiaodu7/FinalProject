"""Unit tests for advanced calculator operations."""

import uuid

import pytest

from app.models.calculation import Calculation
from app.schemas.calculation import CalculationBase


@pytest.mark.parametrize(
    "operation, inputs, expected",
    [
        ("exponentiation", [2, 3], 8),
        ("exponentiation", [5, 2], 25),
        ("exponentiation", [10, 0], 1),
        ("exponentiation", [2, -2], 0.25),
        ("exponentiation", [-2, 3], -8),
        ("exponentiation", [9, 0.5], 3),
        ("modulus", [10, 3], 1),
        ("modulus", [17, 5], 2),
        ("modulus", [20, 4], 0),
        ("modulus", [-10, 3], 2),
        ("modulus", [5.5, 2], 1.5),
    ],
)
def test_advanced_results(operation, inputs, expected):
    calculation = Calculation.create(
        calculation_type=operation,
        user_id=uuid.uuid4(),
        inputs=inputs,
    )

    assert calculation.get_result() == pytest.approx(expected)


@pytest.mark.parametrize(
    "operation, inputs",
    [
        ("modulus", [10, 0]),
        ("modulus", [1]),
        ("modulus", [1, 2, 3]),
        ("exponentiation", [2]),
        ("exponentiation", [2, 3, 4]),
        ("exponentiation", [0, -1]),
        ("exponentiation", [-4, 0.5]),
        ("exponentiation", [10, 10000]),
    ],
)
def test_invalid_advanced_operations(operation, inputs):
    calculation = Calculation.create(
        calculation_type=operation,
        user_id=uuid.uuid4(),
        inputs=inputs,
    )

    with pytest.raises(ValueError):
        calculation.get_result()


@pytest.mark.parametrize(
    "operation, inputs",
    [
        ("modulus", [10, 0]),
        ("modulus", [1, 2, 3]),
        ("exponentiation", [2, 3, 4]),
    ],
)
def test_advanced_schema_validation(operation, inputs):
    with pytest.raises(ValueError):
        CalculationBase(type=operation, inputs=inputs)
