"""Tiny calculator used as an AppDev example target."""

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def divide(a, b):
    """Return a / b as a finite float; safe to call with untrusted input.

    Only plain int and float are accepted: bool, subclasses and all other
    types raise TypeError. ValueError is raised for division by zero, for a
    nan or inf input, and when Python cannot compute a finite float result
    (including an int too large to convert when mixed with a float).
    """
    # Identity checks, so that no user-defined method runs during validation.
    for value in (a, b):
        if type(value) is not int and type(value) is not float:
            raise TypeError("divide() accepts only int and float")
    if b == 0:
        raise ValueError("division by zero")
    # Only floats can be nan or inf; math.isfinite overflows on huge ints.
    for value in (a, b):
        if type(value) is float and not math.isfinite(value):
            raise ValueError("inputs must be finite")
    try:
        result = a / b
    except OverflowError:
        raise ValueError("value out of float range") from None
    if not math.isfinite(result):
        raise ValueError("value out of float range")
    return result
