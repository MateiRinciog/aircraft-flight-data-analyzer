import numpy as np

R_AIR = 287.05 #J / kgK

def calculate_density(pressure_Pa, temperature_K):
    rho = pressure_Pa / (R_AIR * temperature_K)
    return rho

GAMMA_AIR = 1.4 

def speed_of_sound(temperature_K):
    a = np.sqrt(GAMMA_AIR * R_AIR * temperature_K)
    return a   

def mach_number(velocity_m_s, speed_of_sound_m_s):
    mach = velocity_m_s / speed_of_sound_m_s
    return mach

def dynamic_pressure(density_kg_m3, velocity_m_s):
    q = (1 / 2) * (density_kg_m3 * velocity_m_s ** 2)
    return q

def rate_of_climb(altitude_m, time_s):
    roc = altitude_m.diff() / time_s.diff()
    return roc