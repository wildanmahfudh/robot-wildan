import unittest
from firmware.pid import PID


class TestPID(unittest.TestCase):

    def setUp(self):
        self.pid = PID(2.0, 0.5, 0.1)

    # Test 1: Zero error
    def test_zero_error(self):
        self.assertEqual(self.pid.update(50, 50, 0.1), 0)

    # Test 2: Saturasi positif
    def test_saturasi_positif(self):
        for _ in range(10):
            self.assertEqual(
                self.pid.update(100, 0, 0.1), 100
            )
            self.assertEqual(self.pid.integral, 0)

    # Test 3: Saturasi negatif
    def test_saturasi_negatif(self):
        for _ in range(10):
            self.assertEqual(
                self.pid.update(0, 100, 0.1), -100
            )
            self.assertEqual(self.pid.integral, 0)

    # Test 4: Pemulihan integral
    def test_pemulihan_integral(self):
        for arah in (1, -1):
            with self.subTest(arah=arah):

                pid = PID(2.0, 0.5, 0.0)

                # Kondisi normal
                pid.update(10 * arah, 0, 0.1)
                self.assertAlmostEqual(
                    pid.integral, 1 * arah
                )

                # Kondisi saturasi
                output = pid.update(100 * arah, 0, 0.1)
                self.assertEqual(output, 100 * arah)
                self.assertAlmostEqual(
                    pid.integral, 1 * arah
                )

                # Keluar dari saturasi
                output = pid.update(0, 5 * arah, 0.1)
                self.assertAlmostEqual(
                    pid.integral, 0.5 * arah
                )
                self.assertAlmostEqual(
                    output, -9.75 * arah
                )

    # Test 5: Validasi sampling time
    def test_dt_invalid(self):
        for dt in (0, -0.1):
            with self.assertRaises(ValueError):
                self.pid.update(50, 40, dt)


if __name__ == "__main__":
    unittest.main()
