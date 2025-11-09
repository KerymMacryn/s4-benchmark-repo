"""Utility script to run S4 benchmark and output data frames.

This script wraps the functions in ``run_S4_benchmark.py`` and produces
JSON or CSV outputs compatible with the one–line reproducibility command
described in the manuscript.  It currently contains placeholders and
should be filled in with real implementations.
"""

import argparse
import json
import os
import sys
import pandas as pd
from typing import Any, Dict, List

# Ensure that the repository root is on the Python path when running from within
# the scripts directory.  This makes ``scripts`` a package available for import.
script_dir = os.path.dirname(os.path.abspath(__file__))
repo_root = os.path.dirname(script_dir)
if repo_root not in sys.path:
    sys.path.insert(0, repo_root)

try:
    # If scripts is a package, import run_benchmark normally
    from scripts.run_S4_benchmark import run_benchmark  # type: ignore
except ModuleNotFoundError:
    # Fallback: try importing from the repository root
    from run_S4_benchmark import run_benchmark  # type: ignore


def main() -> None:
    parser = argparse.ArgumentParser(description="Run benchmark and emit DataFrames (skeleton)")
    parser.add_argument("--example", type=str, default="S4", help="Example to run (default S4)")
    parser.add_argument("--Lmax", type=int, default=40, help="Spectral truncation parameter")
    parser.add_argument("--runs", type=int, default=10, help="Number of runs (placeholder)")
    parser.add_argument("--out", type=str, default="results/S4_run_demo.json", help="Output JSON file")
    parser.add_argument("--also-scalars", action="store_true", help="Flag to include scalar sector (placeholder)")
    args = parser.parse_args()
    # Use run_benchmark from the companion module
    run_benchmark(args.example, args.Lmax, args.runs, args.out)
    # Read the placeholder JSON and convert to DataFrame
    with open(args.out, "r", encoding="utf-8") as f:
        data = json.load(f)
    df = pd.DataFrame([data])
    csv_out = os.path.splitext(args.out)[0] + ".csv"
    df.to_csv(csv_out, index=False)
    print(f"[DataFrames] Wrote CSV to {csv_out}")


if __name__ == "__main__":
    main()