import sys
from pathlib import Path
import unittest

# Ensure repo root is in sys.path
repo_root = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(repo_root))

from problem_1_2a import calculate_parallelizable_percentage

class test_calculate_parallelizable_percentage(unittest.TestCase):
    def test_output(self):
        """Check that parallelizable percentage is computed correctly for floating point time."""
        result = calculate_parallelizable_percentage(0.5, 2.0)
        self.assertEqual(result, 80)

if __name__ == "__main__":
    unittest.main()
