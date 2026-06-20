import sys
import os
sys.path.append(os.path.abspath(".."))

import numpy as np

def solve_linear_system(A, b):
    return np.linalg.solve(A, b)

def test_linear_system():
    A = np.array([[3, 1],
                  [1, 2]])

    b = np.array([9, 8])

    solution = solve_linear_system(A, b)

    expected = np.linalg.solve(A, b)

    assert np.allclose(solution, expected), "Linear system failed"

if __name__ == "__main__":
    test_linear_system()
    print("Linear system test passed!")