import random
import json
import time
import uuid
import sys

from datetime import datetime
from config import *


def calculate_energy(power):
    energy = (power * INTERVAL) / 3600000
    return round(energy, 6)


def is_peak_hour(hour):

    start_hour, end_hour = PEAK_HOURS

    return start_hour <= hour < end_hour


def is_device_active(device_type, hour):

    normal_probability, peak_probability = DEVICE_ACTIVITY[device_type]

    if is_peak_hour(hour):
        probability = peak_probability
    else:
        probability = normal_probability

    return random.random() < probability


def apply_energy_spike(power):

    if power > 0 and random.random() < SPIKE_PROBABILITY:

        power = power * SPIKE_MULTIPLIER

    return round(power, 2)

def generate_renewable_power(hour):

    sunrise, sunset = SOLAR_HOURS

    if hour < sunrise or hour >= sunset:
        return 0.0

    midpoint = (sunrise + sunset) / 2

    distance = abs(hour - midpoint)

    max_distance = (sunset - sunrise) / 2

    solar_factor = 1 - (distance / max_distance)

    max_power = RENEWABLE_POWER_RANGE[1]

    renewable_power = max_power * solar_factor

    return round(renewable_power, 2)

def generate_reading(home_id, device_id, device_type, current_time=None):

    if current_time is None:
        current_time = datetime.now().astimezone()

    hour = current_time.hour

    min_power, max_power = DEVICES[device_type]

    if is_device_active(device_type, hour):
        power = round(random.uniform(min_power, max_power), 2)
    else:
        power = 0.0
    
    power = apply_energy_spike(power)


    voltage = round(random.uniform(*VOLTAGE_RANGE), 2)

    renewable_power = generate_renewable_power(hour)

    reading = {
        "event_id": str(uuid.uuid4()),
        "timestamp": current_time.isoformat(),
        "home_id": home_id,
        "device_id": device_id,
        "device_type": device_type,
        "power_watts": power,
        "energy_kwh": calculate_energy(power),
        "voltage": voltage,
        "renewable_energy_kwh": calculate_energy(renewable_power)
    }

    return reading


def generate_batch(current_time=None):

    readings = []

    for home_number in range(1, NUM_HOMES + 1):

        home_id = f"H{home_number:03d}"

        for device_number, device_type in enumerate(DEVICES, start=1):

            device_id = f"{home_id}-D{device_number:03d}"

            reading = generate_reading(
                home_id,
                device_id,
                device_type,
                current_time
            )

            readings.append(reading)

    return readings


def generate_sample_data():

    all_readings = []

    for hour in range(24):

        for minute in range(0, 60, 5):

            simulated_time = datetime.now().astimezone().replace(
                hour=hour,
                minute=minute,
                second=0,
                microsecond=0
            )

            readings = generate_batch(simulated_time)

            all_readings.extend(readings)

    with open("data_source/sample_data.json", "w", encoding="utf-8") as file:

        json.dump(all_readings, file, indent=4)

    print("Sample Data Generated Successfully")

    print("Total Readings:", len(all_readings))

# Continuous Data Generation

def start_stream():

    while True:

        readings = generate_batch()

        for reading in readings:

            print(json.dumps(reading))

        time.sleep(INTERVAL)


if __name__ == "__main__":

    if "--sample" in sys.argv:
        generate_sample_data()
    else:
        start_stream()