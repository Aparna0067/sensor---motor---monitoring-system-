
import json
import csv
from datetime import datetime

# Define Sensor Interface
class SensorRecord:
    def __init__(self, sample_id, timestamp, sensor,
                 value, threshold, status):
        self.sample_id = sample_id
        self.timestamp = timestamp
        self.sensor = sensor
        self.value = value
        self.threshold = threshold
        self.status = status

    def validate(self):
        required = [
            self.sample_id, self.timestamp, self.sensor,
            self.value, self.threshold, self.status
        ]

        if any(x is None or x == "" for x in required):
            return False, "Missing or empty input"

        try:
            datetime.fromisoformat(
                self.timestamp.replace("Z", "+00:00")
            )
        except ValueError:
            return False, "Invalid timestamp"

        if self.sensor not in ["voltage", "current", "temperature"]:
            return False, "Invalid sensor type"

        if not isinstance(self.value, (int, float)):
            return False, "Invalid value"

        if not isinstance(self.threshold, (int, float)):
            return False, "Invalid threshold"

        if self.status not in ["open", "pending", "closed"]:
            return False, "Invalid status"

        return True, "Valid input"


# Mock Input
mock_data = {
    "sample_id": "SAMPLE-0001",
    "timestamp": "2026-01-01T08:00:00Z",
    "sensor": "voltage",
    "value": 42,
    "threshold": 60,
    "status": "open"
}

# Convert JSON to Sensor Interface
record = SensorRecord(**mock_data)

# Validation
result, message = record.validate()

print("SENSOR MONITOR")
print("--------------")
print("Sample ID:", record.sample_id)
print("Sensor:", record.sensor)
print("Value:", record.value)
print("Threshold:", record.threshold)
print("Status:", record.status)
print("Validation:", message)

# Test Cases
tests = [
    ("T01", "Normal input", mock_data),
    ("T02", "Missing input", {
        **mock_data, "sensor": ""
    }),
    ("T03", "Constraint violation", {
        **mock_data, "sensor": "unknown"
    })
]

print("\nVALIDATION RESULTS")

for test_id, description, data in tests:
    test_record = SensorRecord(**data)
    passed, output = test_record.validate()
    print(test_id, description, "PASS" if (
        passed == (test_id == "T01")
    ) else "FAIL", "-", output)
