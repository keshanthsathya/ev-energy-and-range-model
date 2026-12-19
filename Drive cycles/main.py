from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from vehicle_parameters import m, Cd, A, Crr, rho, g, theta

from road_load.rolling_resistance import rolling_resistance
from road_load.aerodynamic_drag import aerodynamic_drag
from road_load.grade_force import grade_force
from road_load.inertial_force import inertial_force


project_folder = Path(__file__).parent
file_path = project_folder / "drive_cycle" / "data" / "udds.txt"

df = pd.read_csv(
    file_path,
    sep="\t",
    skiprows=2,
    header=None,
    names=["time_s", "speed_mph"],
)

time = df["time_s"].to_numpy(dtype=float)
speed_mph = df["speed_mph"].to_numpy(dtype=float)

speed_ms = speed_mph * 0.44704
speed_kmph = speed_mph * 1.609344

if len(time) < 2:
    raise ValueError("The drive cycle must contain at least two rows.")

if not np.all(np.isfinite(time)) or not np.all(np.isfinite(speed_ms)):
    raise ValueError("The drive-cycle data contains missing or invalid values.")

if np.any(np.diff(time) <= 0):
    raise ValueError("Time values must be in strictly increasing order.")

if np.any(speed_ms < 0):
    raise ValueError("The drive cycle contains negative speed values.")

acceleration = np.gradient(speed_ms, time)

F_rolling_constant = rolling_resistance(m, Crr, theta)
F_aero = aerodynamic_drag(rho, Cd, A, speed_ms)
F_grade = grade_force(m, theta)
F_inertial = inertial_force(m, acceleration)

F_rolling = np.where(speed_ms > 0, F_rolling_constant, 0.0)

F_total = F_rolling + F_aero + F_grade + F_inertial

P_wheel = F_total * speed_ms
P_wheel_kw = P_wheel / 1000

P_traction = np.maximum(P_wheel, 0.0)
P_braking = np.maximum(-P_wheel, 0.0)

dt = np.diff(time)

traction_energy_intervals = (
    (P_traction[:-1] + P_traction[1:]) / 2
) * dt

braking_energy_intervals = (
    (P_braking[:-1] + P_braking[1:]) / 2
) * dt

traction_energy_kwh = np.concatenate(
    ([0.0], np.cumsum(traction_energy_intervals))
) / 3_600_000

braking_energy_kwh = np.concatenate(
    ([0.0], np.cumsum(braking_energy_intervals))
) / 3_600_000

total_traction_energy = traction_energy_kwh[-1]
total_braking_energy = braking_energy_kwh[-1]

distance_m = np.sum(
    ((speed_ms[:-1] + speed_ms[1:]) / 2) * dt
)

distance_km = distance_m / 1000
duration_s = time[-1] - time[0]

print("\n----- UDDS DRIVE-CYCLE RESULTS -----")
print(f"Cycle duration: {duration_s:.0f} s")
print(f"Distance travelled: {distance_km:.2f} km")
print(f"Maximum speed: {np.max(speed_kmph):.2f} km/h")
print(f"Traction energy at wheels: {total_traction_energy:.3f} kWh")
print(f"Braking energy at wheels: {total_braking_energy:.3f} kWh")

plt.figure(figsize=(13, 6))

plt.plot(time, F_rolling, label="Rolling resistance")
plt.plot(time, F_aero, label="Aerodynamic drag")
plt.plot(time, np.full_like(time, F_grade), label="Grade force")
plt.plot(time, F_inertial, label="Inertial force")
plt.plot(time, F_total, label="Total wheel force", linewidth=2)

plt.xlabel("Time (s)")
plt.ylabel("Force (N)")
plt.title("Tesla Model Y - Dynamic Road-Load Forces (UDDS)")
plt.grid(True)
plt.legend()
plt.tight_layout()

fig, axes = plt.subplots(
    3,
    1,
    figsize=(12, 10),
    sharex=True,
)

axes[0].plot(time, speed_kmph, color="blue")
axes[0].set_ylabel("Speed (km/h)")
axes[0].set_title("UDDS Drive-Cycle Simulation")
axes[0].grid(True)

axes[1].plot(time, P_wheel_kw, color="darkorange")
axes[1].axhline(0, color="black", linewidth=0.8)
axes[1].set_ylabel("Wheel power (kW)")
axes[1].grid(True)

axes[2].plot(
    time,
    traction_energy_kwh,
    label="Traction energy",
    color="green",
)

axes[2].plot(
    time,
    braking_energy_kwh,
    label="Braking energy",
    color="red",
)

axes[2].set_xlabel("Time (s)")
axes[2].set_ylabel("Cumulative energy (kWh)")
axes[2].legend()
axes[2].grid(True)

plt.tight_layout()
plt.show()