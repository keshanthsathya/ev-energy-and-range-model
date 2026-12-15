import numpy as np
import matplotlib.pyplot as plt


from vehicle_parameters import (
    m, Cd, A, Crr, rho, g,
    max_speed, theta, acceleration
)


from road_load.rolling_resistance import rolling_resistance
from road_load.aerodynamic_drag import aerodynamic_drag
from road_load.grade_force import grade_force
from road_load.inertial_force import inertial_force

speed_kmh = np.linspace(0, max_speed, 200)

speed_ms = speed_kmh / 3.6

# Calculate individual forces
F_rolling = rolling_resistance(m, Crr, theta)

F_aero = aerodynamic_drag(rho, Cd, A, speed_ms)

F_grade = grade_force(m, theta)

F_inertial = inertial_force(m, acceleration)

# Plot road-load forces
plt.figure(figsize=(10, 6))

plt.plot(speed_kmh, np.full_like(speed_kmh, F_rolling),
         label="Rolling Resistance")

plt.plot(speed_kmh, F_aero,
         label="Aerodynamic Drag")

plt.plot(speed_kmh, np.full_like(speed_kmh, F_grade),
         label="Grade Force")

plt.plot(speed_kmh, np.full_like(speed_kmh, F_inertial),
         label="Inertial Force")

plt.xlabel("Vehicle Speed (km/h)")
plt.ylabel("Force (N)")

plt.title("Tata Sierra.ev - Road Load Forces")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.show()