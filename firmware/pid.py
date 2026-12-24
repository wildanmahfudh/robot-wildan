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

        if dt <= 0:
            raise ValueError("dt must be positive")

        error = setpoint - measurement

        # Proportional
        P = self.kp * error

        # Integral candidate
        candidate = self.integral + error * dt
        I = self.ki * candidate

        # Derivative
        if self.previous_error is None:
            D = 0.0
        else:
            D = self.kd * (error - self.previous_error) / dt

        # PID output
        output = P + I + D

        # Anti-windup
        delta_i = self.ki * error * dt

        upper = output > self.output_max and delta_i > 0
        lower = output < self.output_min and delta_i < 0

        # Conditional integration
        if not (upper or lower):
            self.integral = candidate

        self.previous_error = error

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

    # Pengujian anti-windup
    test = PID(2.0, 0.5, 0.1)

    for _ in range(10):
        output = test.update(100, 0, 0.1)

    print("Output setelah 10 kali   :", output)
    print("Integral setelah 10 kali :", test.integral)
