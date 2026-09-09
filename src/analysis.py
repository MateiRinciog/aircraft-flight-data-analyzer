from src.calculations import calculate_density, speed_of_sound, mach_number, dynamic_pressure, rate_of_climb
from src.visualization import plot_altitude, plot_velocity, plot_mach, plot_dynamic_pressure, plot_rate_of_climb
from src.summary import generate_summary
from src.validation import validate_flight_data

def classify_flight_phase(row):
        altitude = row["altitude_m"]
        velocity = row["velocity_m_s"]
        roc = row["rate_of_climb_m_s"]

        if altitude <= 10 and velocity <= 80:
            return "GROUND"
        elif roc > 1.5:
            return "CLIMB"
        elif roc < -1.5:
            return "DESCENT"
        else:
            return "CRUISE"


def analyze_flight(flight):
    validate_flight_data(flight)
    
    flight["density_kg_m3"] = calculate_density(flight["pressure_Pa"], flight["temperature_K"])

    flight["speed_of_sound_m_s"] = speed_of_sound(flight["temperature_K"])

    flight["mach_number"] = mach_number(flight["velocity_m_s"], flight["speed_of_sound_m_s"])

    flight["dynamic_pressure_Pa"] = dynamic_pressure(flight["density_kg_m3"], flight["velocity_m_s"])

    flight["rate_of_climb_m_s"] = rate_of_climb(flight["altitude_m"], flight["time_s"])
    
    flight["flight_phase"] = flight.apply(classify_flight_phase, axis=1)

    generate_summary(flight)

    plot_altitude(flight)
    plot_velocity(flight)
    plot_mach(flight)
    plot_dynamic_pressure(flight)
    plot_rate_of_climb(flight)
    
    return flight






