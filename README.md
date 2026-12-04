# Learn Then Test

![An engineering notebook with a worked Python example, a blank page for independent practice, and a test result reading 7 cases passed.](assets/banner.jpg)

Practice a Python concept, then solve a different problem without hints.
LTT runs the checks locally and saves your place so you can stop between exercises.

**Guided practice → New problem without hints → Local checks**

## Start

With Python 3.10 or newer, run this from the project folder:

```sh
python3 ltt.py
```

The first session has a worked explanation and a guided problem about repeated values.
Edit the file shown in the terminal and run `python3 ltt.py check`.
When the checks pass, run `python3 ltt.py` again for the second problem.
The terminal gives you the command to record whether you used help and why your solution works.

Once you have a copy of the repo, LTT runs offline with Python alone. Cloning
this private repo requires GitHub access. Your work and progress stay in
`.ltt/`, which Git ignores. Codex can teach the guided portion using
[AGENTS.md](AGENTS.md); close the chat and disable inline suggestions for the second problem.
The checks run your own Python code on your machine. They check behavior on the
included cases, not the time complexity or whether you actually worked alone.
The help flag records what you report.

If you want to review the reference implementations, open `reference/` after
you have attempted both problems. To verify LTT itself, run
`python3 -m unittest discover -s tests -v`.
