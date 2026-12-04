from pathlib import Path
import runpy
import sys

solution = runpy.run_path(str(Path(sys.argv[1])))["nearby_echo"]
cases = [(([3, 7, 3], 2), True), (([3, 7, 3], 1), False), (([0, 0], 0), False), (([], 5), False), (([2, 4, 5, 2, 2], 1), True), (([-1, -1], 1), True), (([1, 2, 3], 10), False)]
for args, expected in cases:
    actual = solution(*args)
    if type(actual) is not type(expected) or actual != expected:
        sys.exit(f"{args!r}: expected {expected!r}, got {actual!r}")
print(f"{len(cases)} cases passed.")
