from pathlib import Path
import runpy
import sys

solution = runpy.run_path(str(Path(sys.argv[1])))["first_echo"]
cases = [(([7, 4, 4, 7],), 4), (([5, 2, 8],), None), (([],), None), (([0, 0],), 0), (([-2, 0, -2],), -2)]
for args, expected in cases:
    actual = solution(*args)
    if type(actual) is not type(expected) or actual != expected:
        sys.exit(f"{args!r}: expected {expected!r}, got {actual!r}")
print(f"{len(cases)} cases passed.")
