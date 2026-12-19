import numpy as np

def aerodynamic_drag(rho, Cd, A, v):
  F_drag = 0.5 * rho * Cd * A * v**2
  return F_drag