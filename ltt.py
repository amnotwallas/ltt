import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LESSON = ROOT / "lesson"
WORK = ROOT / ".ltt"
PROGRESS = WORK / "progress.json"

def main():
    parser = argparse.ArgumentParser(description="Learn Then Test | Sesión 01")
    parser.add_argument("action", choices=["next", "check"], nargs="?", default="next")
    parser.add_argument("--help-used", choices=["yes", "no"])
    parser.add_argument("--reason", default="")
    args = parser.parse_args()

    WORK.mkdir(exist_ok=True)
    try:
        progress = json.loads(PROGRESS.read_text()) if PROGRESS.exists() else {}
    except (OSError, ValueError):
        print("No pude leer .ltt/progress.json. Conservé el archivo.", file=sys.stderr)
        return 2
    if not isinstance(progress, dict):
        print("El progreso no tiene el formato esperado.", file=sys.stderr)
        return 2

    if "independent" in progress:
        result = progress["independent"]
        label = "con ayuda" if result["help_used"] else "sin ayuda (autorreporte)"
        print(f"Sesión terminada. Variante {label}; pruebas correctas.")
        print(f"Tu explicación: {result['reason']}")
        if result["help_used"]:
            print("Para comprobar transferencia, prueba otra variante que no hayas visto.")
        return 0

    stage = "independent" if "guided" in progress else "guided"
    solution = WORK / f"{stage}.py"
    if not solution.exists():
        solution.write_text((LESSON / stage / "starter.txt").read_text())
    if args.action == "next":
        print((LESSON / stage / "prompt.md").read_text().strip())
        print(f"\nEdita {solution.relative_to(ROOT)}.")
        if stage == "guided":
            print("Comprueba tu solución: python3 ltt.py check")
        else:
            print('Al terminar: python3 ltt.py check --help-used no --reason "Tu explicación"')
            print("Usa --help-used yes si recibiste pistas o consultaste la solución.")
        return 0

    if stage == "independent" and (args.help_used is None or not args.reason.strip()):
        print("Indica si recibiste ayuda y explica brevemente tu enfoque.", file=sys.stderr)
        return 2
    try:
        result = subprocess.run(
            [sys.executable, "-B", str(LESSON / stage / "checks.py"), str(solution)],
            cwd=ROOT, timeout=10, check=False
        )
    except subprocess.TimeoutExpired:
        print("Las pruebas excedieron 10 segundos. El progreso no cambió.", file=sys.stderr)
        return 1
    if result.returncode:
        print("El intento sigue abierto.", file=sys.stderr)
        return 1

    progress[stage] = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "tests_passed": True,
        "help_used": stage == "guided" or args.help_used == "yes",
        "reason": args.reason.strip(),
    }
    pending = WORK / "progress.tmp"
    pending.write_text(json.dumps(progress, ensure_ascii=False, indent=2) + "\n")
    pending.replace(PROGRESS)
    print("Pruebas correctas. Progreso guardado.")
    if stage == "guided":
        print("Cuando quieras intentar la variante: python3 ltt.py")
    return 0

if __name__ == "__main__":
    sys.exit(main())
