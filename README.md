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

Edit the file shown in the terminal and run `python3 ltt.py check`.
Run `python3 ltt.py` again to continue. Once downloaded, LTT runs offline with Python alone.

<details>
<summary>How does LTT work?</summary>

1. **Learn.** Read a worked example and solve a guided problem on the same concept. You can use Codex as a tutor with [AGENTS.md](AGENTS.md).
2. **Try a new problem.** Passing the guided checks unlocks a different exercise. Choose your own approach without hints. If you use help, LTT saves that attempt and gives you a fresh variant. If you also use help on the final variant, independent validation stays pending.
3. **Check and save.** Local tests check your code against the included cases. You record whether you used help and why your solution works. The tests can't verify either claim or measure time complexity.

Your code and progress stay in `.ltt/`, which Git ignores. Run `python3 ltt.py` when you want to pick up where you left off.

</details>

> [!NOTE]
> Open `reference/` after you’ve attempted the exercises LTT gave you if you want to compare solutions.
>
> To verify LTT itself, run `python3 -m unittest discover -s tests -v`.
