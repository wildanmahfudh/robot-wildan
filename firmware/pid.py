class PID:
    def __init__(self, kp, ki, kd,
                 output_min=-100, output_max=100):

        if output_min >= output_max:
            raise ValueError("Invalid output limits")

        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.output_min = output_min
        self.output_max = output_max

        self.integral = 0.0
        self.previous_error = None

    def update(self, setpoint, measurement, dt):
        # Validasi sampling time
        if dt <= 0:
            raise ValueError("dt must be positive")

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

        # PID output
        output = P + I + D

        # Output saturation
        output = max(self.output_min,
                     min(self.output_max, output))

        return output


# Pengujian PID
if __name__ == "__main__":
    pid = PID(2.0, 0.5, 0.1)

    print("===== PID Controller Test =====")
    print("Normal     :", pid.update(50, 40, 0.1))
    print("Upper Limit:", pid.update(100, 0, 0.1))
    print("Lower Limit:", pid.update(0, 100, 0.1))

    try:
        pid.update(50, 40, 0)
    except ValueError as error:
        print("Validation :", error)
