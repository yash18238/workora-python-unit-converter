"""conversions.py: one function for each conversion, and the table the menu is built from.

Done for you: the factors, km_to_miles() (the pattern for every other function) and the CONVERSIONS table.
Yours: TODO 1 and TODO 2. Run "python check.py" after each one.
"""
from __future__ import annotations

# These factors are exact by definition, not rounded measurements: since 1959 an inch has been exactly 2.54 cm,
# and a pound is defined as exactly 0.45359237 kg. Every other length and weight factor here follows from those.
METRES_PER_MILE = 1609.344
METRES_PER_FOOT = 0.3048
CM_PER_INCH = 2.54
KG_PER_POUND = 0.45359237
GRAMS_PER_OUNCE = 28.349523125          # an ounce is 1/16 of a pound

ABSOLUTE_ZERO_C = -273.15               # the coldest possible temperature, in degrees Celsius


# ------------------------------------------------------------------------------ length
def km_to_miles(km: float) -> float:
    """Kilometres to miles. Done for you: every other conversion is one line like this one."""
    return km * 1000 / METRES_PER_MILE


# ------------------------------------------------------------------------------ TODO 1: length and weight

def miles_to_km(miles: float) -> float:
    return miles * METRES_PER_MILE / 1000


def metres_to_feet(metres: float) -> float:
    return metres / METRES_PER_FOOT


def feet_to_metres(feet: float) -> float:
    return feet * METRES_PER_FOOT


def cm_to_inches(cm: float) -> float:
    return cm / CM_PER_INCH


def inches_to_cm(inches: float) -> float:
    return inches * CM_PER_INCH


def kg_to_pounds(kg: float) -> float:
    return kg / KG_PER_POUND


def pounds_to_kg(pounds: float) -> float:
    return pounds * KG_PER_POUND


def grams_to_ounces(grams: float) -> float:
    return grams / GRAMS_PER_OUNCE


def ounces_to_grams(ounces: float) -> float:
    return ounces * GRAMS_PER_OUNCE



# ------------------------------------------------------------------------------ TODO 2: temperature

def check_not_below_absolute_zero(celsius: float, shown: str):
    if celsius < ABSOLUTE_ZERO_C:
        raise ValueError(f"{shown} is below absolute zero.")


def celsius_to_fahrenheit(celsius: float) -> float:
    check_not_below_absolute_zero(celsius, f"{celsius} Celsius")
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    celsius = (fahrenheit - 32) * 5 / 9
    check_not_below_absolute_zero(celsius, f"{fahrenheit} Fahrenheit")
    return celsius


def celsius_to_kelvin(celsius: float) -> float:
    check_not_below_absolute_zero(celsius, f"{celsius} Celsius")
    return celsius - ABSOLUTE_ZERO_C


def kelvin_to_celsius(kelvin: float) -> float:
    celsius = kelvin + ABSOLUTE_ZERO_C
    check_not_below_absolute_zero(celsius, f"{kelvin} Kelvin")
    return celsius



# ------------------------------------------------------------------------------ the menu's table (done)
# (group, from unit, to unit, function). The menu numbers them 1, 2, 3 and so on in this order. To add a
# conversion, write its function above and add one line here: the menu and the checks pick it up.
CONVERSIONS = [
    ('Length', 'km', 'miles', km_to_miles),
    ('Length', 'miles', 'km', miles_to_km),
    ('Length', 'm', 'feet', metres_to_feet),
    ('Length', 'feet', 'm', feet_to_metres),
    ('Length', 'cm', 'inches', cm_to_inches),
    ('Length', 'inches', 'cm', inches_to_cm),
    ('Weight', 'kg', 'pounds', kg_to_pounds),
    ('Weight', 'pounds', 'kg', pounds_to_kg),
    ('Weight', 'g', 'ounces', grams_to_ounces),
    ('Weight', 'ounces', 'g', ounces_to_grams),
    ('Temperature', 'Celsius', 'Fahrenheit', celsius_to_fahrenheit),
    ('Temperature', 'Fahrenheit', 'Celsius', fahrenheit_to_celsius),
    ('Temperature', 'Celsius', 'Kelvin', celsius_to_kelvin),
    ('Temperature', 'Kelvin', 'Celsius', kelvin_to_celsius),
]
