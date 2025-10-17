import sys
from pathlib import Path
import unittest
import numpy as np

# Ensure repo root is in sys.path
repo_root = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(repo_root))

from problem_1_2b import compute_multiplication, generate_matrix

class TestMultiplicationOutput(unittest.TestCase):
    def test_output(self):
        """Check matrix multiplication is correct with multiprocessing"""
        n = 100
        np.random.seed(1)
        import random
        random.seed(1)  # ensure deterministic generation

        # Generate matrices as Python lists to match student implementation
        A = generate_matrix(n)
        B = generate_matrix(n)

        # Reference result using NumPy
        C_ref = np.array(A) @ np.array(B)

        # Compute with different worker counts
        C_1 = np.array(compute_multiplication(A, B, 1))
        C_2 = np.array(compute_multiplication(A, B, 2))
        C_4 = np.array(compute_multiplication(A, B, 4))

        # Assertions: all parallel results should match the reference
        np.testing.assert_array_equal(C_1, C_ref, "1-worker result differs from NumPy reference")
        np.testing.assert_array_equal(C_2, C_ref, "2-worker result differs from NumPy reference")
        np.testing.assert_array_equal(C_4, C_ref, "4-worker result differs from NumPy reference")

if __name__ == "__main__":
    unittest.main()
