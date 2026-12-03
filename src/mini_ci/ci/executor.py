import subprocess
import time


def run_steps(steps):
    """Run steps in order. The first failing step stops the pipeline (like GitHub Actions)."""
    results = []
    for step in steps:
        print(f"\n▶ {step['name']}: {step['run']}")
        start = time.time()
        code = subprocess.run(step["run"], shell=True).returncode
        ok = code == 0
        results.append({"name": step["name"], "ok": ok, "seconds": round(time.time() - start, 2)})
        print("  ✔ passed" if ok else f"  ✘ failed (exit code {code})")
        if not ok:
            break
    return results
