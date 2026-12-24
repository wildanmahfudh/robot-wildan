from pid import PID

# Parameter PID
pid = PID(2.0, 0.5, 0.1)

# Parameter motor
setpoint = 50.0
rpm = 0.0
max_rpm = 120.0
tau = 1.0

# Parameter simulasi
dt = 0.1
duration = 10

print("===== MOTOR PID SIMULATION =====")
print("Waktu (s) | Target RPM | Aktual RPM | Output (%)")
print("-" * 47)

for step in range(int(duration / dt) + 1):

    time = step * dt

    # Perhitungan PID
    output = pid.update(setpoint, rpm, dt)

    # Menampilkan hasil simulasi
    if step <= 3 or step % 10 == 0:
        print(f"{time:9.1f} | {setpoint:10.2f} | "
              f"{rpm:10.2f} | {output:10.2f}")

    # Model respons motor orde pertama
    target_rpm = max_rpm * output / 100
    rpm += (target_rpm - rpm) * dt / tau
