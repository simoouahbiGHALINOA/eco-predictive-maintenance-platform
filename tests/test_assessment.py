import unittest

from eco_predictive_maintenance_platform import Reading, assess


class AssessTests(unittest.TestCase):
    def test_healthy_reading_is_low(self) -> None:
        self.assertEqual(assess(Reading(2.0, 40.0)).status, "low")

    def test_highest_signal_drives_score(self) -> None:
        result = assess(Reading(7.0, 40.0))
        self.assertAlmostEqual(result.score, 0.5)
        self.assertEqual(result.status, "elevated")

    def test_rejects_invalid_thresholds_and_values(self) -> None:
        with self.assertRaises(ValueError):
            assess(Reading(-1.0, 40.0))
        with self.assertRaises(ValueError):
            assess(Reading(1.0, 40.0), vibration_warning=10, vibration_critical=5)
        with self.assertRaises(ValueError):
            assess(Reading(float("nan"), 40.0))


if __name__ == "__main__":
    unittest.main()
