import numpy as np

def rolling_resistance(m, Crr, theta=0, g=9.81):
  theta_rad= np.radians(theta)
  f_rolling = Crr * m* g* np.cos(theta_rad)
  return f_rolling