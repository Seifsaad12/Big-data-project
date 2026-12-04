# Smart Home Devices (Power in Watts)

DEVICES = {
    "AC": (1000, 2500),
    "Refrigerator": (100, 300),
    "TV": (60, 200),
    "Computer": (150, 500),
    "Lights": (10, 60)
}

# Number of monitored homes
NUM_HOMES = 5

# Data generation interval in seconds
INTERVAL = 5

# Normal voltage range
VOLTAGE_RANGE = (210, 240)

# Peak usage hours
PEAK_HOURS = (18, 23)

# Sudden energy spike settings
SPIKE_PROBABILITY = 0.05
SPIKE_MULTIPLIER = 2.0

# Renewable energy output in Watts
RENEWABLE_POWER_RANGE = (0, 500)


# peak hours
# Device activation probabilities (Normal, Peak)

DEVICE_ACTIVITY = {
    "AC": (0.40, 0.85),
    "Refrigerator": (0.65, 0.75),
    "TV": (0.20, 0.80),
    "Computer": (0.30, 0.70),
    "Lights": (0.15, 0.95)
}


# Solar energy production hours
SOLAR_HOURS = (6, 18)