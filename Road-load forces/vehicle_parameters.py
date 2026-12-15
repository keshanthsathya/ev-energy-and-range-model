
import numpy as np

# Tata Sierra.ev - Vehicle Parameters

m = 2130              # Vehicle mass (kg)
Cd = 0.30             # Assumed drag coefficient
A = 2.70              # Estimated frontal area (m^2)
Crr = 0.010           # Assumed rolling resistance coefficient
wheel_radius = 0.37105  # Nominal wheel radius (m)

# Environmental parameters
rho = 1.225           # Air density (kg/m^3)
g = 9.81              # Gravity (m/s^2)

# Simulation parameters
max_speed = 160       # km/h (assumed simulation limit)
road_grade = 2        # Road gradient (%)
acceleration = 0.1    # m/s^2

# Convert road gradient to angle
road_grade = 2
theta = np.degrees(np.arctan(road_grade / 100))