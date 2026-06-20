import sys
import os

# -----------------------------
# FORCE PROJECT ROOT ACCESS
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from src.numerical_methods import bisection_method


# -----------------------------
# TEST
# -----------------------------
def test_bisection_method():
    f = lambda x: x**2 - 4  # root at x = 2

    root = bisection_method(f, 0, 3)

    assert abs(root - 2) < 1e-3, "Root finding failed"

    print("Root finding test passed!")


if __name__ == "__main__":
    test_bisection_method()