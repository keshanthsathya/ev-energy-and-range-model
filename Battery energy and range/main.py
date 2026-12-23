from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from vehicle_parameters import m, Cd, A, Crr, rho, theta

from road_load.rolling_resistance import rolling_resistance
from road_load.aerodynamic_drag import aerodynamic_drag
from road_load.grade_force import grade_force
from road_load.inertial_force import inertial_force


# Battery and drivetrain parameters

usable_battery_capacity_kwh = 60.0

motor_efficiency = 0.90
drivetrain_efficiency = 0.95

auxiliary_power_w = 500.0

regen_braking_efficiency = 0.60
max_regen_power_kw = 20.0

manufacturer_claimed_range_km = 500.0


project_folder = Path(__file__).parent
file_path = project_folder / "drive_cycle" / "data" / "HWFET.txt"

df = pd.read_csv(
    file_path,
    sep="\t",
    skiprows=2,
    usecols=[0, 1],
    header=None,
    names=["time_s", "speed_mph"]
)

# Select the first HWFET run

df = df[df["time_s"] <= 765].copy()

time = df["time_s"].to_numpy(dtype=float)
speed_mph = df["speed_mph"].to_numpy(dtype=float)


# Check drive-cycle data

if len(time) < 2:
    raise ValueError("The drive cycle must contain at least two rows.")

if not np.all(np.isfinite(time)) or not np.all(np.isfinite(speed_mph)):
    raise ValueError("The drive-cycle data contains missing or invalid values.")

if np.any(np.diff(time) <= 0):
    raise ValueError("Time values must be in strictly increasing order.")

if np.any(speed_mph < 0):
    raise ValueError("The drive cycle contains negative speed values.")



speed_ms = speed_mph * 0.44704
speed_kmph = speed_ms * 3.6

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


# Calculate battery power

traction_efficiency = motor_efficiency * drivetrain_efficiency

P_traction_elec = P_traction / traction_efficiency

P_regen_elec = np.minimum(
    P_braking * regen_braking_efficiency,
    max_regen_power_kw * 1000.0
)

P_aux_elec = np.full_like(time, auxiliary_power_w)

P_batt_gross = P_traction_elec + P_aux_elec
P_batt_net = P_batt_gross - P_regen_elec


# Calculate time intervals

dt = np.diff(time)


# Calculate energy at the wheels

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


# Calculate battery energy

battery_energy_intervals = (
    (P_batt_net[:-1] + P_batt_net[1:]) / 2
) * dt

battery_energy_kwh = np.concatenate(
    ([0.0], np.cumsum(battery_energy_intervals))
) / 3_600_000

net_battery_energy_kwh = battery_energy_kwh[-1]


# Calculate distance and duration

distance_m = np.sum(
    ((speed_ms[:-1] + speed_ms[1:]) / 2) * dt
)

distance_km = distance_m / 1000
duration_s = time[-1] - time[0]


# Calculate energy consumption and range

if distance_km <= 0:
    raise ValueError("Drive-cycle distance must be greater than zero.")

if net_battery_energy_kwh <= 0:
    raise ValueError("Net battery energy must be greater than zero.")

energy_consumption_wh_per_km = (
    net_battery_energy_kwh * 1000
) / distance_km

estimated_range_km = (
    usable_battery_capacity_kwh * 1000
) / energy_consumption_wh_per_km

range_difference_km = estimated_range_km - manufacturer_claimed_range_km

range_difference_percent = (
    range_difference_km / manufacturer_claimed_range_km
) * 100


# Display results

print("\n----- HWFET DRIVE-CYCLE RESULTS -----")

print(f"Cycle duration: {duration_s:.0f} s")
print(f"Distance travelled: {distance_km:.2f} km")
print(f"Maximum speed: {np.max(speed_kmph):.2f} km/h")

print(f"Traction energy at wheels: {traction_energy_kwh[-1]:.3f} kWh")
print(f"Braking energy at wheels: {braking_energy_kwh[-1]:.3f} kWh")

print(f"Net battery energy used: {net_battery_energy_kwh:.3f} kWh")
print(f"Energy consumption: {energy_consumption_wh_per_km:.2f} Wh/km")

print(f"Usable battery capacity: {usable_battery_capacity_kwh:.1f} kWh")
print(f"Estimated range: {estimated_range_km:.2f} km")

print(f"Manufacturer WLTP range: {manufacturer_claimed_range_km:.0f} km")
print(f"Difference from claim: {range_difference_km:+.2f} km")
print(f"Percentage difference: {range_difference_percent:+.2f}%")


# Plot road-load forces

plt.figure(figsize=(13, 6))

plt.plot(time, F_rolling, label="Rolling resistance")
plt.plot(time, F_aero, label="Aerodynamic drag")
plt.plot(time, np.full_like(time, F_grade), label="Grade force")
plt.plot(time, F_inertial, label="Inertial force")
plt.plot(time, F_total, label="Total wheel force", linewidth=2)

plt.xlabel("Time (s)")
plt.ylabel("Force (N)")
plt.title("Vehicle Road-Load Forces - HWFET")
plt.grid(True)
plt.legend()
plt.tight_layout()


# Plot speed, power and energy

fig, axes = plt.subplots(3, 1, figsize=(12, 10), sharex=True)

axes[0].plot(time, speed_kmph, color="blue")
axes[0].set_ylabel("Speed (km/h)")
axes[0].set_title("HWFET Drive-Cycle Simulation")
axes[0].grid(True)

axes[1].plot(time, P_wheel_kw, color="darkorange")
axes[1].axhline(0, color="black", linewidth=0.8)
axes[1].set_ylabel("Wheel power (kW)")
axes[1].grid(True)

axes[2].plot(
    time,
    traction_energy_kwh,
    label="Traction energy at wheels",
    color="green"
)

axes[2].plot(
    time,
    braking_energy_kwh,
    label="Braking energy at wheels",
    color="red"
)

axes[2].plot(
    time,
    battery_energy_kwh,
    label="Net battery energy used",
    color="blue"
)

axes[2].set_xlabel("Time (s)")
axes[2].set_ylabel("Cumulative energy (kWh)")
axes[2].legend()
axes[2].grid(True)

plt.tight_layout()
plt.show()