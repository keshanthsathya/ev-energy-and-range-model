import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate UDDS data file
file_path = Path(__file__).parent / "data" / "udds.txt"

# Read EPA driving cycle data
df = pd.read_csv(
    file_path,
    sep="\t",
    skiprows=2,
    header=None,
    names=["time_s", "speed_mph"]
)

df["speed_ms"] = df["speed_mph"] * 0.44704

df["speed_kmh"] = df["speed_ms"] * 3.6

df["acceleration"] = np.gradient(
    df["speed_ms"],
    df["time_s"]
)

print("\nUDDS Driving Cycle Data:")
print(df.head(10))

# -------------------------------
# GRAPH 1: SPEED VS TIME
# -------------------------------

plt.figure(figsize=(12, 5))

plt.plot(
    df["time_s"],
    df["speed_kmh"],
    linewidth=1.2,
    label="UDDS Speed"
)

plt.xlabel("Time (seconds)")
plt.ylabel("Vehicle Speed (km/h)")
plt.title("EPA UDDS - Speed vs Time")

plt.grid(True)
plt.legend()
plt.tight_layout()


# -------------------------------
# GRAPH 2: ACCELERATION VS TIME
# -------------------------------

plt.figure(figsize=(12, 5))

plt.plot(
    df["time_s"],
    df["acceleration"],
    linewidth=1.2,
    label="UDDS Acceleration"
)

plt.xlabel("Time (seconds)")
plt.ylabel("Acceleration (m/s²)")
plt.title("EPA UDDS - Acceleration vs Time")

plt.grid(True)
plt.legend()
plt.tight_layout()


# Display both graphs
plt.show()