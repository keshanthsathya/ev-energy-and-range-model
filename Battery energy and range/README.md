# EV Energy and Range Model – Battery Energy and Range

## 1. Overview

This third stage estimates the battery energy consumption and driving range of a **2025 Tesla Model Y RWD** using the HWFET driving cycle. It builds on the road-load and drive-cycle calculations from the previous stages.

## 2. Vehicle Parameters

| Parameter | Value | Classification |
|---|---:|---|
| Vehicle mass | 1,928 kg | Model input; verify for selected variant |
| Drag coefficient | 0.22 | Assumption |
| Frontal area | 2.62 m² | Estimate |
| Rolling resistance coefficient | 0.010 | Assumption |
| Air density | 1.225 kg/m³ | Assumption |
| Road grade | 0% | Assumption |
| Usable battery capacity | 60 kWh | Estimate for a comparable 2025 Model Y RWD [2] |
| Motor efficiency | 90% | Assumption |
| Drivetrain efficiency | 95% | Assumption |
| Auxiliary load | 500 W | Assumption |
| Regenerative braking efficiency | 60% | Assumed wheel-to-battery efficiency |
| Regenerative power limit | 20 kW | Assumed limit at battery input |

The battery estimate is not a confirmed India-specific usable capacity.

## 3. Driving Cycle

The simulation uses the first HWFET run, from 0 to 765 seconds. The cycle data was obtained from DieselNet [3]. Refer to the uploaded [`HWFET.txt`](drive_cycle/data/HWFET.txt) file in the `drive_cycle/data` folder for the cycle data. Speed is converted from mph to m/s; acceleration is estimated from speed and time.

## 4. Road-load Forces

The road-load functions calculate rolling resistance, aerodynamic drag, grade force and inertial force. Their sum gives total wheel force:

`Total wheel force = rolling resistance + aerodynamic drag + grade force + inertial force`

## 5. Wheel Power and Energy

`Wheel power = total wheel force × speed`

Positive wheel power represents traction demand; negative wheel power represents braking demand. Power is integrated over time to calculate energy.

Battery power includes the traction efficiency, auxiliary load and recovered regenerative power. Energy consumption and range are calculated as:

`Consumption (Wh/km) = net battery energy (Wh) / distance (km)`

`Estimated range (km) = usable battery energy (Wh) / consumption (Wh/km)`

## 6. Methodology

1. Load the HWFET time and speed data.
2. Calculate acceleration and road-load forces.
3. Calculate wheel power and separate traction and braking power.
4. Apply efficiencies, the auxiliary load and the regenerative power limit.
5. Calculate battery energy, Wh/km and estimated range.
6. Compare the estimate with the claimed WLTP range.

## 7. Outputs

- Cycle duration, distance and maximum speed.
- Wheel traction and braking energy.
- Net battery energy, energy consumption and estimated range.
- Claimed range and the difference from the model estimate.
- Plots of forces, speed, wheel power and cumulative energy.

## 8. Technologies

- Python
- NumPy – numerical calculations
- Pandas – drive-cycle data processing
- Matplotlib – plots

## 9. Assumptions and Limitations

- Fixed efficiencies, auxiliary load and regenerative limit; these are model assumptions.
- Flat road, no wind and fixed vehicle parameters.
- Regenerative power is limited at the battery input; friction braking handles the remainder.
- The estimated range assumes the cycle repeats at the same average consumption.
### HWFET and WLTP Range Comparison

| Parameter | Result |
|---|---:|
| HWFET energy consumption | 136.22 Wh/km |
| Estimated usable battery capacity | 60 kWh |
| HWFET estimated range | 440.47 km |
| Manufacturer's WLTP range | 500 km |
| Difference | 59.53 km lower (11.91%) |

The estimated range is **11.91% lower** than Tesla's WLTP-rated range.
This comparison is approximate because the driving cycles, test conditions
and model assumptions differ. The gap cannot be attributed to the cycle
alone, and the comparison does not validate the model's accuracy.

A WLTP speed trace could provide a closer comparison, but it would not
reproduce the full WLTP test procedure.

## 10. Project Structure

```text
Battery energy and range/
├── README.md
├── main.py
├── vehicle_parameters.py
├── road_load/
│   ├── rolling_resistance.py
│   ├── aerodynamic_drag.py
│   ├── grade_force.py
│   └── inertial_force.py
└── drive_cycle/
│   ├── aerodynamic_drag.py
│   ├── grade_force.py
│    └── data/
│      └── HWFET.txt
├──results
```

## 11. Execution

Open a terminal in the folder containing `main.py` and install the required packages:

```bash
python -m pip install numpy pandas matplotlib
```

Run the simulation:

```bash
python main.py
```

## 12. Future Work

- Study the effect of efficiency, auxiliary load and regenerative braking assumptions.
- Include speed-dependent efficiencies and battery state-of-charge limits.

## 13. References

1. [Autocar India – 2025 Model Y India review](https://www.autocarindia.com/car-reviews/2025-tesla-model-y-india-review-is-the-hype-real-436284): reports the original India-spec RWD's **500 km WLTP** rating.
2. [EV Database – 2025 Model Y RWD](https://ev-database.org/uk/car/3103/Tesla-Model-Y-RWD): estimates **60 kWh usable** and **64 kWh total** for a comparable model.
3. [DieselNet – EPA Highway Fuel Economy Test Cycle](https://dieselnet.com/standards/cycles/hwfet.php): HWFET cycle information. The project input is [`drive_cycle/data/HWFET.txt`](drive_cycle/data/HWFET.txt).
4. [Tesla India – Model Y](https://www.tesla.com/en_in/modely): currently lists 500 km WLTP for the Premium RWD; the original 2025 RWD claim is documented in reference 1.

The model's range is calculated by the program from its inputs; it is not an externally verified figure.
