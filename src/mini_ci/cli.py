import argparse
import sys

from .ci.executor import run_steps
from .ci.history import record_run, show_history
from .ci.pipeline import load_pipeline
from .files.exceptions import FileCorrupted, FileNotFound


def cmd_run(args):
    try:
        pipeline = load_pipeline(args.pipeline)
    except FileNotFound:
        print(f"Error: pipeline file not found: {args.pipeline}")
        return 1
    except FileCorrupted:
        print(f"Error: cannot read {args.pipeline} (see details above)")
        return 1

    results = run_steps(pipeline["steps"])
    record_run(pipeline.get("name", "unnamed"), results)
    ok = all(r["ok"] for r in results)
    print("\nPipeline passed ✔" if ok else "\nPipeline failed ✘")
    return 0 if ok else 1


def cmd_history(_args):
    show_history()
    return 0


def main():
    parser = argparse.ArgumentParser(prog="mini-ci", description="Tiny YAML-driven CI runner")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="run the pipeline")
    run.add_argument("-p", "--pipeline", default="pipeline.yaml", help="pipeline file (default: pipeline.yaml)")
    run.set_defaults(func=cmd_run)

    sub.add_parser("history", help="show previous runs").set_defaults(func=cmd_history)

    args = parser.parse_args()
    sys.exit(args.func(args))
