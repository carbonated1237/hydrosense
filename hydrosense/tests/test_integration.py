import sys
import os
sys.path.append(os.path.abspath(".."))

import numpy as np

# -----------------------------
# NUMERICAL INTEGRATION
# -----------------------------
def numerical_integration(x, y):
    return np.trapezoid(y, x)


# -----------------------------
# TEST FUNCTION
# -----------------------------
def test_integration():
    x = np.linspace(0, 10, 100)
    y = x  # integral of x is x^2/2

    result = numerical_integration(x, y)

    expected = (10 ** 2) / 2  # 50

    assert abs(result - expected) < 1, "Integration failed"

    print("Integration test passed!")


if __name__ == "__main__":
    test_integration()