import sys
from pathlib import Path
import unittest
import subprocess
import time

# Ensure repo root is in sys.path
repo_root = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(repo_root))



def run_code(script_name, **kwargs):
    """Run the target script with given kwargs and return runtime in seconds."""
    cmd = [sys.executable, script_name]
    for k, v in kwargs.items():
        cmd.append(f"--{k}")
        cmd.append(str(v))

    start = time.perf_counter()
    subprocess.run(cmd, capture_output=True, text=True, check=True)
    end = time.perf_counter()
    return end - start


class TestMultiprocessingPerformance(unittest.TestCase):
    def test_scaling(self):
        inputs = {'n': 1000}
        workers_list = [1, 2, 4, 8]
        expected_speedups = {2: 1.5, 4: 2.5, 8: 3.5}

        runtimes = {}
        print("\n[INFO] Running multiprocessing scaling test")
        for w in workers_list:
            kwargs = dict(inputs)
            kwargs["workers"] = w
            runtime = run_code("problem_1_2b.py", **kwargs)
            runtimes[w] = runtime
            print(f"[INFO] Workers={w}, runtime={runtime:.3f}s")

        base = workers_list[0]

        # Default check: all runtimes should be <= base runtime
        for w in workers_list[1:]:
            self.assertLess(
                runtimes[w], runtimes[base],
                f"Expected {w} workers faster than {base}. "
                f"Got base={runtimes[base]:.3f}s vs {w}={runtimes[w]:.3f}s"
            )

        # Optional stricter check: expected speedups relative to base
        if expected_speedups:
            for w, factor in expected_speedups.items():
                if w not in runtimes or base not in runtimes:
                    continue
                actual = runtimes[base] / runtimes[w]
                self.assertGreaterEqual(
                    actual, factor,
                    f"Expected at least {factor:.2f} speedup with {w} workers vs base {base}. Got {actual:.2f}"
                )


if __name__ == "__main__":
    unittest.main()
