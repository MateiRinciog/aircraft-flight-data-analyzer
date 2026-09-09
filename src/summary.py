def generate_summary(flight):
    total_flight_time = (flight["time_s"].max() - flight["time_s"].min()) / 60

    min_altitude = flight["altitude_m"].min()
    max_altitude = flight["altitude_m"].max()

    min_velocity = flight["velocity_m_s"].min()
    max_velocity = flight["velocity_m_s"].max()

    max_mach = flight["mach_number"].max()
    min_density = flight["density_kg_m3"].min()
    max_dynamic_pressure = flight["dynamic_pressure_Pa"].max()
    min_speed_of_sound = flight["speed_of_sound_m_s"].min()

    max_rate_of_climb = flight["rate_of_climb_m_s"].max()
    max_rate_of_descent = flight["rate_of_climb_m_s"].min()

    cruise = flight[flight["flight_phase"] == "CRUISE"]

    average_cruise_altitude = cruise["altitude_m"].mean()
    average_cruise_mach = cruise["mach_number"].mean()

    time_interval = flight["time_s"].shift(-1) - flight["time_s"]
    time_interval = time_interval.fillna(0)

    ground_time = time_interval[flight["flight_phase"] == "GROUND"].sum() / 60
    climb_time = time_interval[flight["flight_phase"] == "CLIMB"].sum() / 60
    cruise_time = time_interval[flight["flight_phase"] == "CRUISE"].sum() / 60
    descent_time = time_interval[flight["flight_phase"] == "DESCENT"].sum() / 60

    print("\nFLIGHT SUMMARY")
    print("-" * 40)

    print(f"Total flight time: {total_flight_time:.1f} min")

    print(f"\nMinimum altitude: {min_altitude:.1f} m")
    print(f"Maximum altitude: {max_altitude:.1f} m")

    print(f"\nMinimum velocity: {min_velocity:.1f} m/s")
    print(f"Maximum velocity: {max_velocity:.1f} m/s")

    print(f"\nMaximum Mach: {max_mach:.2f}")
    print(f"Minimum air density: {min_density:.3f} kg/m³")
    print(f"Maximum dynamic pressure: {max_dynamic_pressure:.1f} Pa")
    print(f"Minimum speed of sound: {min_speed_of_sound:.1f} m/s")

    print(f"\nMaximum rate of climb: {max_rate_of_climb:.2f} m/s")
    print(f"Maximum rate of descent: {max_rate_of_descent:.2f} m/s")

    print(f"\nAverage cruise altitude: {average_cruise_altitude:.1f} m")
    print(f"Average cruise Mach: {average_cruise_mach:.2f}")

    print("\nTIME BY FLIGHT PHASE")
    print("-" * 40)

    print(f"Ground: {ground_time:.1f} min")
    print(f"Climb: {climb_time:.1f} min")
    print(f"Cruise: {cruise_time:.1f} min")
    print(f"Descent: {descent_time:.1f} min")
    
    

