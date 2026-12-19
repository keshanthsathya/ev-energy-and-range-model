import numpy as np

# Tesla Model Y Premium RWD

m = 1928
Cd = 0.22
A = 2.62
Crr = 0.010
wheel_radius = 0.35605
rho = 1.225
g = 9.81

# Simulation parameters

max_speed = 201
road_grade = 0
acceleration = 0.1


theta = np.degrees(
    np.arctan(road_grade / 100)
)