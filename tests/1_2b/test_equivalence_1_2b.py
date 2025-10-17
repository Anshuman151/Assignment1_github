import sys
from pathlib import Path
import unittest

# Ensure repo root is in sys.path
repo_root = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(repo_root))

from problem_1_2b import main


class TestEquivalence(unittest.TestCase):
    def test_equivalence(self):
        """Check that main returns the same output for different inputs."""        
        input_sets = [(100, 1), (100, 2), (100, 4)]

        # Run all variants
        results = []
        for inp in input_sets:
            result = main(*inp)
            results.append(result)

        # Compare all to the first
        base = results[0]
        for i, res in enumerate(results[1:], start=1):
            self.assertEqual(
                res, base,
                f"Output mismatch between call 0 and call {i}:\n{base}\nvs\n{res}"
            )


if __name__ == "__main__":
    unittest.main()
