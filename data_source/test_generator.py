import unittest
from unittest.mock import patch
import data_generator

import unittest
from unittest.mock import patch
import data_generator

from data_generator import (
    calculate_energy,
    is_peak_hour,
    generate_renewable_power,
    generate_batch,
    apply_energy_spike
)

from config import NUM_HOMES, DEVICES

from data_generator import (
    calculate_energy,
    is_peak_hour,
    generate_renewable_power,
    generate_batch
)

from config import NUM_HOMES, DEVICES


class TestDataGenerator(unittest.TestCase):

    def test_energy_calculation(self):
        self.assertEqual(calculate_energy(1800), 0.0025)

    def test_peak_hours(self):
        self.assertFalse(is_peak_hour(10))
        self.assertTrue(is_peak_hour(18))
        self.assertTrue(is_peak_hour(20))
        self.assertFalse(is_peak_hour(23))

    def test_renewable_energy(self):
        self.assertEqual(generate_renewable_power(2), 0.0)
        self.assertEqual(generate_renewable_power(9), 250.0)
        self.assertEqual(generate_renewable_power(12), 500.0)
        self.assertEqual(generate_renewable_power(22), 0.0)

    def test_batch_size(self):
        readings = generate_batch()

        expected_size = NUM_HOMES * len(DEVICES)

        self.assertEqual(len(readings), expected_size)

    def test_energy_spike(self):

        with patch.object(data_generator, "SPIKE_PROBABILITY", 1.0):

            self.assertEqual(apply_energy_spike(1800), 3600)

    def test_no_energy_spike(self):

        with patch.object(data_generator, "SPIKE_PROBABILITY", 0.0):

            self.assertEqual(apply_energy_spike(1800), 1800)

    def test_inactive_device_spike(self):

        with patch.object(data_generator, "SPIKE_PROBABILITY", 1.0):

            self.assertEqual(apply_energy_spike(0), 0.0)
    def test_unique_event_ids(self):

        readings = generate_batch()

        event_ids = []

        for reading in readings:

            event_ids.append(reading["event_id"])

        self.assertEqual(
            len(event_ids),
            len(set(event_ids))
        )

    def test_data_schema(self):

        expected_fields = {
            "event_id",
            "timestamp",
            "home_id",
            "device_id",
            "device_type",
            "power_watts",
            "energy_kwh",
            "voltage",
            "renewable_energy_kwh"
        }

        readings = generate_batch()

        for reading in readings:

            self.assertEqual(
                set(reading.keys()),
                expected_fields
            )

if __name__ == "__main__":
    unittest.main()