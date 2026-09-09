def validate_flight_data(flight):
    
    negative_velocity_count = (flight["velocity_m_s"] < 0).sum()
    if negative_velocity_count > 0:
        negative_velocity = flight[flight["velocity_m_s"] < 0]
        print(negative_velocity)

    negative_altitude_count = (flight["altitude_m"] < 0).sum()
    if negative_altitude_count > 0:
        negative_altitude = flight[flight["altitude_m"] < 0]
        print(negative_altitude)

    invalid_temperature_count = (flight["temperature_K"] <= 0).sum()
    if invalid_temperature_count > 0:
        invalid_temperature = flight[flight["temperature_K"] <= 0]
        print(invalid_temperature)

    invalid_pressure_count = (flight["pressure_Pa"] <= 0).sum()
    if invalid_pressure_count > 0:
        invalid_pressure = flight[flight["pressure_Pa"] <= 0]
        print(invalid_pressure)

    time_ordered = flight["time_s"].is_monotonic_increasing

    duplicate_time_count = flight["time_s"].duplicated().sum()
    if duplicate_time_count > 0:
        duplicate_time = flight[flight["time_s"].duplicated()]
        print(duplicate_time)

    missing_values = flight.isnull().sum()
    print(f"Missing values:\n{missing_values}")
    print(f"Invalid velocities: {negative_velocity_count}")
    print(f"Invalid altitudes: {negative_altitude_count}")
    print(f"Invalid temperatures: {invalid_temperature_count}")
    print(f"Invalid pressures: {invalid_pressure_count}")
    print(f"Duplicate timestamps: {duplicate_time_count}")
    print(f"Time correctly ordered: {time_ordered}")
    
   