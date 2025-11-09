# S4 Benchmark Repository

This repository provides a worked example for estimating heat–kernel coefficients and
extracting a spectral gap on the four–sphere (S4) in the context of the
Spectral Emergence Paradigm (SEP). It is intended as a companion to the
manuscript and as a self–contained reproducibility package.

## Structure

```
s4_benchmark_repo/
├── notebooks/
│   └── S4_benchmark.ipynb        # Main Jupyter notebook with the worked example
├── scripts/
│   ├── run_S4_benchmark.py       # Entry point for scripted runs (CLI)
│   └── DataFrames.py             # Utility script referenced in one–line runs
├── tests/
│   └── test_s4_benchmark.py      # pytest unit tests
├── results/
│   └── example_S4_demo/
│       └── S4_run_demo.json      # Example output JSON with placeholder data
├── logs/
│   └── run_environment.txt       # Environment information for reproducibility
├── requirements.txt              # Python dependencies
├── environment.yml               # Conda environment (optional)
└── CHECKSUMS.txt                 # SHA256 checksums of result files
```

## Quick start

Assuming you have a Python environment with the required packages installed,
you can reproduce the example run via:

    python scripts/run_S4_benchmark.py --example S4 --Lmax 40 --runs 10 --out results/S4_run_demo.json

Alternatively, run the DataFrames script used in the paper:

    python scripts/DataFrames.py --example S4 --Lmax 40 --runs 10 --out results/S4_run_demo.json

Both commands will assemble the operator on S4 using a spectral truncation,
estimate the heat–kernel coefficients \(a_0,a_2,a_4\), compute the first nonzero
eigenvalue (gap), and save results to the specified JSON file. The generated
figures are stored in `figures/` if the appropriate flags are set.

## Reproducibility

The file `logs/run_environment.txt` records the Python version, package versions
and the commit hash from the repository at the time of execution. The
`CHECKSUMS.txt` file lists the SHA256 hash of the main result file. This
information, together with the Jupyter notebook, allows one to reproduce all
numbers and figures appearing in the worked example.

## License

This repository is provided for academic purposes. All code is released
under the MIT license unless explicitly stated otherwise.