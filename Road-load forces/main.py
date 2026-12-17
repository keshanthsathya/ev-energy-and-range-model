from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from vehicle_parameters import (
    m, Cd, A, Crr, rho, g, theta
)


from road_load.rolling_resistance import rolling_resistance
from road_load.aerodynamic_drag import aerodynamic_drag
from road_load.grade_force import grade_force
from road_load.inertial_force import inertial_force


project_folder = Path(__file__).parent

file_path = project_folder / "drive_cycle" / "data" / "udds.txt"

# Load UDDS driving cycle
df = pd.read_csv(
    file_path,
    sep="\t",
    skiprows=2,
    header=None,
    names=["time_s", "speed_mph"]
)


speed_ms = df["speed_mph"].to_numpy() * 0.44704

time = df["time_s"].to_numpy()


acceleration = np.gradient(speed_ms, time)
F_rolling = rolling_resistance(m, Crr, theta)
F_aero = aerodynamic_drag(rho, Cd, A, speed_ms)
F_grade = grade_force(m, theta)
F_inertial = inertial_force(m, acceleration)

F_total = F_rolling + F_aero + F_grade + F_inertial

# Plot forces against time
plt.figure(figsize=(13, 6))

plt.plot(time, np.full_like(time, F_rolling),
         label="Rolling Resistance")

plt.plot(time, F_aero,
         label="Aerodynamic Drag")

plt.plot(time, np.full_like(time, F_grade),
         label="Grade Force")

plt.plot(time, F_inertial,
         label="Inertial Force")

plt.plot(time, F_total,
         label="Total Tractive Force",
         linewidth=2)

plt.xlabel("Time (seconds)")
plt.ylabel("Force (N)")
plt.title("Tesla Model Y - Dynamic Road Load Forces (UDDS)")

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()