# tests/test_conversions.py
import math
import pytest

from app.conversions import UnitConversion
from app.constants import unit_stores, POUND_TO_DOLL, DOLL_TO_POUND

# --------- helpers ---------
def approx(a, b, tol=1e-3):
    return math.isclose(a, b, rel_tol=tol, abs_tol=tol)

# format_calc (non-currency vs currency)
def test_format_calc_rounds_non_currency_to_3dp():
    u = UnitConversion(0)
    # 1 / 3 -> 0.333333... should round to 0.333
    assert u.format_calc(1/3, "Distance") == 0.333

def test_format_calc_currency_two_decimals_and_trailing_zero():
    # Converting $10 -> £ should be 10 * 0.74 = 7.4
    result = UnitConversion(10).make_calc("Currency", "Dollar (US)", "Pounds")
    assert result == "7.40"  # should add trailing zero

# Temperature 
@pytest.mark.parametrize(
    "value, from_u, to_u, expected",
    [
        (100, "Celsius", "Fahrenheit", 212.0),
        (32,  "Fahrenheit", "Celsius", 0.0),
        (273.15, "Kelvin", "Celsius", 0.0),
        (68, "Fahrenheit", "Kelvin", 293.15),  # 68F = 20C = 293.15K
    ],
)
def test_temperature_conversions(value, from_u, to_u, expected):
    out = UnitConversion(value).make_calc("Temperature", from_u, to_u)
    assert approx(out, expected)

# Distance 
@pytest.mark.parametrize(
    "value, from_u, to_u, expected",
    [
        (1, "Miles", "Kilometres", 1.60934),
        (1, "Kilometres", "Miles", 0.621371),   # ≈ 1000/1609.34
        (500, "Metres", "Kilometres", 0.5),
        (39.37, "Inches", "Metres", 1.0),
        (3.281, "Feet", "Metres", 1.0),
        (1.0, "Yard", "Metres", 0.9144),
    ],
)
def test_distance_conversions(value, from_u, to_u, expected):
    out = UnitConversion(value).make_calc("Distance", from_u, to_u)
    assert approx(out, expected)

# Currency (uses Pounds as base) 
def test_pounds_to_dollars_uses_constant_and_formats_to_2dp():
    value = 1
    out = UnitConversion(value).make_calc("Currency", "Pounds", "Dollar (US)")
    # should be a string with two decimals
    assert out == f"{round(value * POUND_TO_DOLL, 2):.2f}"

def test_dollars_to_pounds_uses_constant_and_formats_to_2dp():
    value = 2
    out = UnitConversion(value).make_calc("Currency", "Dollar (US)", "Pounds")
    assert out == f"{round(value * DOLL_TO_POUND, 2):.2f}"

# Mass
@pytest.mark.parametrize(
    "value, from_u, to_u, expected",
    [
        (1, "Kilogram", "Pound", 2.205),
        (10, "Pound", "Kilogram", 4.535),  # 10 / 2.205 ≈ 4.535
        (1000, "Gram", "Kilogram", 1.0),
        (1, "Kilogram", "Gram", 1000.0),
    ],
)
def test_mass_conversions(value, from_u, to_u, expected):
    out = UnitConversion(value).make_calc("Mass", from_u, to_u)
    assert approx(out, expected)

# Sanity checks on base units used by make_calc 
def test_internal_base_units_match_second_key():
    # The implementation relies on list(unit_stores[measure])[1] being the base.
    expected_bases = {
        "Temperature": "Celsius",
        "Distance": "Metres",
        "Currency": "Pounds",
        "Mass": "Kilogram",
    }
    for measure, base in expected_bases.items():
        assert list(unit_stores[measure])[1] == base
