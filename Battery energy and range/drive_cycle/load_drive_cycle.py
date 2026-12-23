from pathlib import Path

import numpy as np
import pandas as pd


def load_drive_cycle():
    file_path = Path(__file__).parent / "data" / "HWFET.txt"

    df = pd.read_csv(
        file_path,
        sep="\t",
        skiprows=2,
        usecols=[0, 1],
        header=None,
        names=["time_s", "speed_mph"]
    )

    df = df[df["time_s"] <= 765].copy()

    df["speed_ms"] = df["speed_mph"] * 0.44704

    df["speed_kmh"] = df["speed_ms"] * 3.6

    df["acceleration"] = np.gradient(
        df["speed_ms"],
        df["time_s"]
    )

    return df