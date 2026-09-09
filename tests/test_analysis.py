import pandas as pd

from src.analysis import classify_flight_phase


def test_ground_phase():
    row = pd.Series({
        "altitude_m": 0,
        "velocity_m_s": 20,
        "rate_of_climb_m_s": 0
    })

    assert classify_flight_phase(row) == "GROUND"


def test_climb_phase():
    row = pd.Series({
        "altitude_m": 1000,
        "velocity_m_s": 150,
        "rate_of_climb_m_s": 5
    })

    assert classify_flight_phase(row) == "CLIMB"


def test_descent_phase():
    row = pd.Series({
        "altitude_m": 8000,
        "velocity_m_s": 220,
        "rate_of_climb_m_s": -4
    })

    assert classify_flight_phase(row) == "DESCENT"


def test_cruise_phase():
    row = pd.Series({
        "altitude_m": 10000,
        "velocity_m_s": 230,
        "rate_of_climb_m_s": 0.2
    })

    assert classify_flight_phase(row) == "CRUISE"