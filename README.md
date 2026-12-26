# complementary-imu-filter

A one-axis complementary-filter update that combines a gyro prediction with an accelerometer angle estimate.

## How it works

It computes α(previous angle + gyro rate · Δt) + (1 − α) accelerometer angle. Angles are degrees, gyro rate is degrees per second, and Δt is seconds.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m complementary_imu_filter '{"previous_deg":10,"gyro_rate_dps":2,"accel_angle_deg":12,"dt_s":0.5,"alpha":0.98}'
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The update is a teaching-level scalar model. It does not handle angle wraparound, gyro-bias estimation, axis coupling, vibration rejection, or accelerometer calibration; it is not a complete orientation estimator.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
