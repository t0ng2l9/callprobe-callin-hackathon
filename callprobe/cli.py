"""CLI: python -m callprobe.cli [--json]  -- runs all scenarios
against the reference ScriptedAgent and prints a reliability report."""
import argparse
import json
import sys

from .runner import ScriptedAgent, run_scenario
from .scenarios import SCENARIOS


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="callprobe")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    reports = [run_scenario(s, ScriptedAgent())[1] for s in SCENARIOS]
    if args.json:
        print(json.dumps([r.to_dict() for r in reports], indent=2))
    else:
        for r in reports:
            print(f"{'PASS' if r.passed else 'FAIL'}  {r.scenario_id}  "
                  f"score={r.score:.2f}")
            for f in r.findings:
                if not f.passed:
                    print(f"      x {f.check}: {f.detail}")
        mean = sum(r.score for r in reports) / len(reports)
        print(f"\n{sum(r.passed for r in reports)}/{len(reports)} scenarios "
              f"passed, mean check score {mean:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
