import numpy as np

def grade_force(m, theta):
    theta_rad = np.radians(theta)

    F_grade = m * 9.81 * np.sin(theta_rad)
    return F_grade