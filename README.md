# Aircraft Flight Data Analyzer

A modular Python project for analyzing aircraft flight data and calculating relevant aerospace engineering parameters.

The project processes a synthetic flight dataset representing a complete flight profile:

**GROUND → CLIMB → CRUISE → DESCENT → GROUND**

Starting from basic input data such as time, altitude, velocity, atmospheric temperature, and pressure, the application validates the dataset, calculates derived aerospace parameters, detects flight phases, generates a numerical flight summary, creates engineering plots, and runs automated tests.

The project was developed as a portfolio project focused on combining **Python, data analysis, software engineering, and aerospace engineering concepts**.

---

## Project Objectives

The main objectives of this project are:

- Process structured flight data using Python and pandas
- Validate input data before performing engineering calculations
- Apply atmospheric and flight-mechanics equations
- Calculate derived aircraft and atmospheric parameters
- Automatically identify major flight phases
- Generate a numerical flight summary
- Visualize important flight parameters using Matplotlib
- Organize the application into reusable Python modules
- Verify the main calculations using automated tests

---

## Dataset

The input dataset is stored in:

```text
data/flight_data.csv
```

The dataset is **synthetic and was generated specifically for this project**.

It contains 341 observations representing a complete flight profile.

### Input Variables

| Variable | Description | Unit |
|---|---|---|
| `time_s` | Elapsed flight time | s |
| `altitude_m` | Aircraft altitude | m |
| `velocity_m_s` | Aircraft velocity | m/s |
| `temperature_K` | Atmospheric temperature | K |
| `pressure_Pa` | Atmospheric pressure | Pa |

The data reproduce a physically plausible sequence:

```text
GROUND → CLIMB → CRUISE → DESCENT → GROUND
```

The dataset does not contain measurements from a real aircraft. It was generated specifically to support the engineering analysis and software-development objectives of the project.

---

## Data Validation

Before performing the engineering calculations, the application checks the input data for possible quality problems.

The validation stage checks for:

- Missing values
- Negative velocities
- Negative altitudes
- Invalid temperatures
- Invalid pressures
- Duplicate timestamps
- Incorrectly ordered timestamps

The purpose of this stage is to prevent invalid input data from propagating into the engineering calculations.

---

## Engineering Calculations

The main aerospace calculations are implemented in:

```text
src/calculations.py
```

### Air Density

Air density is calculated using the ideal gas relation:

$$
\rho = \frac{p}{RT}
$$

where:

- $\rho$ = air density [kg/m³]
- $p$ = atmospheric pressure [Pa]
- $R = 287.05$ J/(kg·K)
- $T$ = atmospheric temperature [K]

The calculated density is stored in:

```text
density_kg_m3
```

---

### Speed of Sound

The local speed of sound is calculated using:

$$
a = \sqrt{\gamma RT}
$$

where:

- $a$ = speed of sound [m/s]
- $\gamma = 1.4$
- $R = 287.05$ J/(kg·K)
- $T$ = atmospheric temperature [K]

Since atmospheric temperature changes during the flight, the local speed of sound also changes.

---

### Mach Number

Mach number is calculated using:

$$
M = \frac{V}{a}
$$

where:

- $M$ = Mach number
- $V$ = aircraft velocity [m/s]
- $a$ = local speed of sound [m/s]

This allows aircraft velocity to be interpreted relative to the local acoustic conditions.

---

### Dynamic Pressure

Dynamic pressure is calculated using:

$$
q = \frac{1}{2}\rho V^2
$$

where:

- $q$ = dynamic pressure [Pa]
- $\rho$ = air density [kg/m³]
- $V$ = aircraft velocity [m/s]

Dynamic pressure provides an indication of how aerodynamic loading evolves throughout the flight.

---

### Rate of Climb

The vertical rate is calculated from consecutive altitude and time measurements:

$$
ROC = \frac{\Delta h}{\Delta t}
$$

where:

- $ROC$ = rate of climb [m/s]
- $\Delta h$ = change in altitude [m]
- $\Delta t$ = change in time [s]

Positive values represent climb, while negative values represent descent.

---

## Flight Phase Detection

Each observation is automatically classified into one of four flight phases:

- `GROUND`
- `CLIMB`
- `CRUISE`
- `DESCENT`

The classification uses:

- Altitude
- Aircraft velocity
- Rate of climb

The current logic identifies:

- Low-altitude and low-speed conditions as `GROUND`
- Positive vertical rates above a defined threshold as `CLIMB`
- Negative vertical rates below a defined threshold as `DESCENT`
- Remaining airborne observations as `CRUISE`

The resulting flight sequence is:

```text
GROUND → CLIMB → CRUISE → DESCENT → GROUND
```

---

## Flight Summary

After processing the dataset, the program generates a numerical summary containing:

- Total flight time
- Minimum altitude
- Maximum altitude
- Minimum velocity
- Maximum velocity
- Maximum Mach number
- Minimum air density
- Minimum speed of sound
- Maximum dynamic pressure
- Maximum rate of climb
- Maximum rate of descent
- Average cruise altitude
- Average cruise Mach number
- Time spent in each flight phase

This provides a compact overview of the analyzed flight.

---

## Data Visualization

The project generates five engineering plots using Matplotlib.

### Altitude Profile

Shows the evolution of aircraft altitude throughout the complete flight.

![Altitude Profile](plots/altitude_vs_time.png)

### Velocity Profile

Shows how aircraft velocity changes during the flight.

![Velocity Profile](plots/velocity_vs_time.png)

### Mach Number Profile

Shows the evolution of Mach number during the flight.

![Mach Number Profile](plots/mach_vs_time.png)

### Dynamic Pressure Profile

Shows how dynamic pressure changes as aircraft velocity and atmospheric density vary.

![Dynamic Pressure Profile](plots/dynamic_pressure_vs_time.png)

### Rate of Climb Profile

Shows the vertical behavior of the aircraft during climb, cruise, and descent.

![Rate of Climb Profile](plots/rate_of_climb_vs_time.png)

---

## Project Structure

```text
aircraft-flight-data-analyzer/
│
├── data/
│   └── flight_data.csv
│
├── plots/
│   ├── altitude_vs_time.png
│   ├── velocity_vs_time.png
│   ├── mach_vs_time.png
│   ├── dynamic_pressure_vs_time.png
│   └── rate_of_climb_vs_time.png
│
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   ├── calculations.py
│   ├── summary.py
│   ├── validation.py
│   └── visualization.py
│
├── tests/
│   ├── test_analysis.py
│   └── test_calculations.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Module Responsibilities

### `main.py`

Application entry point.

Responsibilities:

- Loads the flight dataset
- Starts the flight-analysis pipeline

### `analysis.py`

Coordinates the complete analysis.

Responsibilities:

- Calls the validation module
- Calculates derived engineering parameters
- Performs flight-phase classification
- Generates the flight summary
- Generates the plots

### `calculations.py`

Contains the main aerospace engineering calculations:

- Air density
- Speed of sound
- Mach number
- Dynamic pressure
- Rate of climb

### `validation.py`

Contains the data-quality validation logic.

### `summary.py`

Calculates and displays the final flight summary.

### `visualization.py`

Generates and saves the engineering plots.

---

## Automated Testing

The project uses **pytest** to verify the main engineering calculations and flight-phase classification logic.

The current test suite contains **9 automated tests** covering:

- Air density calculation
- Speed of sound calculation
- Mach number calculation
- Dynamic pressure calculation
- Rate of climb calculation
- Ground phase classification
- Climb phase classification
- Cruise phase classification
- Descent phase classification

Run the complete test suite using:

```bash
python -m pytest
```

Current result:

```text
9 passed
```

---

## Technologies Used

- Python
- pandas
- NumPy
- Matplotlib
- pytest
- Git

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd aircraft-flight-data-analyzer
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment and install the dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Project

Run the application from the project root:

```bash
python main.py
```

The program will:

1. Load the flight dataset
2. Validate the input data
3. Calculate the engineering parameters
4. Classify the flight phases
5. Generate the numerical flight summary
6. Generate and save the engineering plots

---

## Future Improvements

Possible future extensions include:

- Using real ADS-B flight data
- Reconstructing geographic trajectories using latitude and longitude
- Adding additional flight phases such as take-off and approach
- Comparing multiple flights
- Adding aircraft-performance metrics
- Generating automatic analysis reports
- Integrating with an aviation data API
- Processing real-time flight data

---

## Development Process and AI Assistance

This project was implemented as a hands-on aerospace engineering and Python portfolio project.

The code was written, executed, tested, and progressively improved during the development process rather than being generated as a complete finished application.

**ChatGPT was used as a development and learning assistant during the project.**

AI assistance was used for:

- Generating the initial synthetic flight dataset
- Defining the initial project scope and development roadmap
- Providing step-by-step guidance during implementation
- Explaining Python, pandas, Matplotlib, and software-engineering concepts when required
- Reviewing code written during development
- Helping identify and correct bugs
- Suggesting the modular project architecture
- Suggesting automated test cases
- Reviewing the expected physical behavior of the engineering calculations
- Assisting with README documentation and GitHub presentation

The implementation process was interactive: individual components were written and tested progressively, with AI primarily used for guidance, explanation, debugging, and code review.

The objective was to develop practical Python skills while applying concepts from aerospace engineering and maintaining a clear understanding of the implemented calculations and software structure.