import pandas as pd
from src.analysis import analyze_flight


def main():
    flight = pd.read_csv("data/flight_data.csv")
    analyze_flight(flight)
    
if __name__ == "__main__":
    main()