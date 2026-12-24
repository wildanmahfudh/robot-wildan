class PID:
    def __init__(self, kp, ki, kd):
        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.integral = 0.0
        self.previous_error = None

    def update(self, setpoint, measurement, dt):
        error = setpoint - measurement

        # Proportional
        P = self.kp * error

        # Integral
        self.integral += error * dt
        I = self.ki * self.integral

        # Derivative
        if self.previous_error is None:
            D = 0.0
        else:
            D = self.kd * (error - self.previous_error) / dt

        self.previous_error = error

        return P + I + D


# Pengujian PID
if __name__ == "__main__":
    pid = PID(2.0, 0.5, 0.1)

    print("Output PID 1:", pid.update(50, 40, 0.1))
    print("Output PID 2:", pid.update(50, 42, 0.1))
