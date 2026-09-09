import pandas as pd

from src.calculations import calculate_density, speed_of_sound, mach_number, dynamic_pressure, rate_of_climb


def test_calculate_density():
    rho = calculate_density(101325, 288.15)
    assert round(rho, 3) == 1.225


def test_speed_of_sound():
    a = speed_of_sound(288.15)
    assert round(a, 1) == 340.3


def test_mach_number():
    mach = mach_number(170, 340)
    assert mach == 0.5


def test_dynamic_pressure():
    q = dynamic_pressure(1.225, 100)
    assert q == 6125


def test_rate_of_climb():
    altitude = pd.Series([0, 100, 250])
    time = pd.Series([0, 10, 20])

    roc = rate_of_climb(altitude, time)

    assert round(roc.iloc[1], 2) == 10.00
    assert round(roc.iloc[2], 2) == 15.00