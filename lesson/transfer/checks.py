from pathlib import Path
import runpy
import sys

solution = runpy.run_path(str(Path(sys.argv[1])))["first_retry"]
cases = [
    (([(1, "api"), (4, "db"), (6, "api")], 5), 2),
    (([(1, "api"), (4, "db"), (6, "api")], 4), None),
    (([(1, "api"), (8, "api"), (11, "api")], 3), 2),
    (([(4, "api"), (4, "db"), (4, "api")], 0), 2),
    (([(1, "a"), (2, "b"), (3, "b"), (4, "a")], 4), 2),
    (([(1, "api")], 5), None),
    (([], 0), None),
]
for args, expected in cases:
    actual = solution(*args)
    if type(actual) is not type(expected) or actual != expected:
        sys.exit(f"{args!r}: expected {expected!r}, got {actual!r}")
print(f"{len(cases)} cases passed.")
