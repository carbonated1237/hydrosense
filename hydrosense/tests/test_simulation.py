import sys
import os

# -----------------------------
# FORCE PROJECT ROOT ACCESS
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from src.simulation import soil_moisture_simulation


# -----------------------------
# TEST SIMULATION
# -----------------------------
def test_simulation():
    result = soil_moisture_simulation(
        initial_moisture=40,
        rainfall=[1, 2, 1],
        evap_rate=[1, 1, 1],
        steps=2
    )

    assert isinstance(result, (list, tuple)), "Output must be a list or tuple"
    assert len(result) > 0, "Simulation returned empty result"
    assert min(result) >= 0, "Moisture below 0"
    assert max(result) <= 100, "Moisture above 100"

    print("Simulation test passed!")


if __name__ == "__main__":
    test_simulation()