import statistics
import math

def analyze_measurements(values):
    if len(values) < 2:
        raise ValueError("At least two measurements required")

    return {
        "Mean": statistics.mean(values),
        "Minimum": min(values),
        "Maximum": max(values),
        "Standard deviation": statistics.stdev(values),
        "Standard uncertainty":
            statistics.stdev(values) / math.sqrt(len(values))
    }

if __name__ == "__main__":
    # Example laboratory measurements
    measurements = [10.2, 10.4, 10.1, 10.3, 10.2]

    for name, value in analyze_measurements(measurements).items():
        print(f"{name}: {value:.4f}")
