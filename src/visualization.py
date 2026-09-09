import matplotlib.pyplot as plt

def plot_altitude(flight):
    plt.figure()
    plt.plot(flight["time_s"] / 60, flight["altitude_m"])
    plt.title("Altitude Profile")
    plt.xlabel("Time [min]")
    plt.ylabel("Altitude [m]")
    plt.grid()
    plt.tight_layout()
    plt.savefig("plots/altitude_vs_time.png")
    plt.show()
    
def plot_velocity(flight):
    plt.figure()
    plt.plot(flight["time_s"] / 60, flight["velocity_m_s"])
    plt.title("Velocity Profile")
    plt.xlabel("Time [min]")
    plt.ylabel("Velocity [m/s]")
    plt.grid()
    plt.tight_layout()
    plt.savefig("plots/velocity_vs_time.png")
    plt.show()
    
def plot_mach(flight):
    plt.figure()
    plt.plot(flight["time_s"] / 60, flight["mach_number"])
    plt.title("Mach Number Profile")
    plt.xlabel("Time [min]")
    plt.ylabel("Mach")
    plt.grid()
    plt.tight_layout()
    plt.savefig("plots/mach_vs_time.png")
    plt.show()
    
def plot_dynamic_pressure(flight):
    plt.figure()
    plt.plot(flight["time_s"] / 60, flight["dynamic_pressure_Pa"])
    plt.title("Dynamic Pressure Profile")
    plt.xlabel("Time [min]")
    plt.ylabel("Dynamic Pressure [Pa]")
    plt.grid()
    plt.tight_layout()
    plt.savefig("plots/dynamic_pressure_vs_time.png")
    plt.show()
    
def plot_rate_of_climb(flight):
    plt.figure()
    plt.plot(flight["time_s"] / 60, flight["rate_of_climb_m_s"])
    plt.title("Rate of Climb Profile")
    plt.xlabel("Time [min]")
    plt.ylabel("Rate of climb [m/s]")
    plt.grid()
    plt.tight_layout()
    plt.savefig("plots/rate_of_climb_vs_time.png")
    plt.show()