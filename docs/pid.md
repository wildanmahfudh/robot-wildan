# PID Motor Controller

## Deskripsi

Program ini merupakan implementasi sistem kendali PID
untuk mengatur kecepatan motor menggunakan Python.

Sistem menggunakan metode closed-loop control untuk
meminimalkan selisih antara setpoint dan kecepatan aktual.

## Parameter PID

| Parameter | Nilai | Keterangan |
|-----------|-------|------------|
| Kp | 2.0 | Proportional Gain |
| Ki | 0.5 | Integral Gain |
| Kd | 0.1 | Derivative Gain |
| dt | 0.1 s | Sampling Time |
| Output Min | -100 | Batas minimum |
| Output Max | 100 | Batas maksimum |

## Parameter Simulasi

- Setpoint: 50 RPM
- Initial Speed: 0 RPM
- Maximum Speed: 120 RPM
- Time Constant: 1 detik
- Simulation Duration: 10 detik

## Fitur

- PID Controller
- Output Saturation
- Sampling Time Validation
- Motor Response Simulation

## Struktur Program

- firmware/pid.py
  Implementasi algoritma PID.

- firmware/simulation.py
  Simulasi respons kecepatan motor.

## Cara Menjalankan

Jalankan perintah dari direktori utama repository.

### Pengujian PID

```bash
python3 firmware/pid.py
```

### Simulasi Motor

```bash
python3 firmware/simulation.py
```

## Hasil yang Diharapkan

Kecepatan motor meningkat secara bertahap mendekati
setpoint 50 RPM dengan keluaran PID yang dibatasi
antara -100 hingga 100.
