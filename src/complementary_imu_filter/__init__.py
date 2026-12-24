from __future__ import annotations

def solve(previous_deg, gyro_rate_dps, accel_angle_deg, dt_s, alpha):
    if dt_s<0 or not 0<=alpha<=1: raise ValueError("dt nonnegative and alpha in [0,1]")
    return alpha*(previous_deg+gyro_rate_dps*dt_s)+(1-alpha)*accel_angle_deg
