# EV Energy and Range Model – Road-load Forces

## 1. Overview

This module models the longitudinal road-load forces acting on a **Tesla Model Y Premium RWD** using Python and the EPA Urban Dynamometer Driving Schedule (UDDS).

It calculates individual force components and the total longitudinal wheel force required to follow the driving cycle.

## 2. Vehicle Parameters

| Parameter | Symbol | Value | Classification |
|---|---|---:|---|
| Vehicle mass | $m$ | 1,928 kg | Manufacturer specification |
| Drag coefficient | $C_d$ | 0.22 | Assumption |
| Frontal area | $A$ | 2.62 m² | Engineering estimate |
| Rolling resistance coefficient | $C_{rr}$ | 0.010 | Assumption |
| Air density | $\rho$ | 1.20 kg/m³ | Assumption |
| Gravitational acceleration | $g$ | 9.81 m/s² | Standard value |
| Nominal wheel radius | $r$ | 0.35605 m | Calculated |
| Road grade | — | 0% | Assumption |

**Note:** Only the vehicle mass and tyre configuration are based on the cited Tesla specifications. The drag coefficient, frontal area and rolling resistance coefficient are provisional model inputs.

## 3. Road-load Force Equations

The model calculates four longitudinal force components.

### Rolling Resistance

$$
F_{rr}=C_{rr}mg\cos\theta
$$

### Aerodynamic Drag

$$
F_{aero}=\frac{1}{2}\rho C_d A v^2
$$

### Grade Force

$$
F_{grade}=mg\sin\theta
$$

### Inertial Force

$$
F_{inertia}=ma
$$

### Total Required Wheel Force

$$
\boxed{F_{total}=F_{rr}+F_{aero}+F_{grade}+F_{inertia}}
$$

A positive force indicates a propulsion requirement; a negative force indicates a braking requirement.

## 4. Driving Cycle

The **EPA Urban Dynamometer Driving Schedule (UDDS)** is used as the vehicle speed input.

- Source: US Environmental Protection Agency (EPA).
- Input parameters: Time (s) and target speed (mph).
- Speed is converted into m/s.
- Acceleration is calculated numerically using `numpy.gradient()`.

$$
v_{m/s}=v_{mph}\times0.44704
$$

$$
a=\frac{dv}{dt}
$$

## 5. Methodology

1. Define vehicle parameters.
2. Load and process EPA UDDS data.
3. Calculate vehicle acceleration.
4. Calculate the four road-load forces.
5. Determine total required wheel force.
6. Plot individual forces and total force against time.

## 6. Technologies

- Python
- NumPy – Numerical calculations
- Pandas – Driving-cycle data processing
- Matplotlib – Data visualization

## 7. Assumptions and Limitations

- Constant vehicle mass and aerodynamic parameters.
- Constant rolling resistance coefficient.
- Flat road (0% grade).
- Constant air density.
- Zero wind speed.
- Rotational inertia is not included.
- Drivetrain and motor losses are not included.
- Battery efficiency and regenerative braking are not modelled.

The results represent a simplified longitudinal vehicle dynamics simulation, not measured vehicle performance.

## 8. Project Structure

```text
Road-load forces/
│
├── README.md
├── SOURCES.md
├── requirements.txt
├── main.py
├── vehicle_parameters.py
│
├── road_load/
│   ├── __init__.py
│   ├── rolling_resistance.py
│   ├── aerodynamic_drag.py
│   ├── grade_force.py
│   └── inertial_force.py
│
├── drive_cycle/
│   ├── __init__.py
│   ├── load_drive_cycle.py
│   └── data/
│       └── udds.txt
│
└── results/
```

## 9. Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the simulation from the `Road-load forces` directory:

```bash
python main.py
```

## 10. Future Work

1. **Drive Cycles:** Implement and compare additional driving cycles.
2. **Battery Energy and Range:** Estimate battery energy consumption and vehicle driving range.
3. **Sensitivity Study:** Analyse the influence of vehicle parameters and assumptions on energy consumption and range.
4. **Final Report:** Document methodology, results, analysis and conclusions.

## 11. References

1. [Tesla India – Model Y Specifications](https://www.tesla.com/en_in/modely)
2. [Tesla Model Y Owner's Manual – Wheels and Tires](https://www.tesla.com/ownersmanual/modely/en_in/GUID-FDDB10EF-FFA9-46EB-B8CC-03614AE92B6B.html)
3. [US EPA – Dynamometer Drive Schedules](https://www.epa.gov/vehicle-and-fuel-emissions-testing/dynamometer-drive-schedules)
4. [NREL – Aerodynamic Drag Reduction and Road-load Modelling](https://www.nrel.gov/docs/fy17osti/64610.pdf)
