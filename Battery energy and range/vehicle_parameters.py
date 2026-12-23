import numpy as np

# Tesla Model Y Premium RWD

m = 1928
Cd = 0.22
A = 2.62
Crr = 0.010
wheel_radius = 0.35605
rho = 1.225
g = 9.81

# Battery parameters

total_battery_capacity_kwh = 63
usable_battery_capacity_kwh = 60
claimed_range_km = 500

# Motor and Drivetrain parameters

motor_efficiency = 0.90
drivetrain_efficiency = 0.95
auxiliary_power = 500
regen_braking_efficiency = 0.60
regen_power_limit = 20000

# Simulation parameters

max_speed = 201
road_grade = 0
acceleration = 0.1


theta = np.degrees(
    np.arctan(road_grade / 100)
)