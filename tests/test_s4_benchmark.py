"""Unit tests for the S4 benchmark skeleton.

These tests are designed to check basic properties of the skeleton code.  They
do not perform real numerical computations.  When the implementation is
completed, these tests should be adapted to verify correctness.
"""

import os
import json
import pytest

from scripts import run_S4_benchmark


def test_analytic_a_coeffs_consistency() -> None:
    """Analytic coefficients should return finite floats and positive a0."""
    a0, a2, a4 = run_S4_benchmark.analytic_a_coeffs_S4(radius=1.0)
    assert isinstance(a0, float)
    assert isinstance(a2, float)
    assert isinstance(a4, float)
    assert a0 > 0


def test_assembly_functions_exist() -> None:
    """Ensure assembly functions are defined and raise NotImplementedError."""
    with pytest.raises(NotImplementedError):
        run_S4_benchmark.generate_s4_mesh(2)
    with pytest.raises(NotImplementedError):
        run_S4_benchmark.construct_spectral_basis(20)
    with pytest.raises(NotImplementedError):
        run_S4_benchmark.assemble_ED_spectral(20)
    with pytest.raises(NotImplementedError):
        run_S4_benchmark.assemble_ED_fem((None, None))


def test_pipeline_end_to_end_smallN(tmp_path) -> None:
    """Run the skeleton pipeline with a small N and verify JSON output exists."""
    out_path = tmp_path / "S4_run_test.json"
    run_S4_benchmark.run_benchmark("S4", 10, 1, str(out_path))
    assert out_path.exists()
    data = json.loads(out_path.read_text())
    assert "params" in data
    assert "a_coeffs" in data
    assert "lambda1" in data


def test_print_env_info(capsys) -> None:
    """The environment info printer should produce output without error."""
    run_S4_benchmark.print_env_info()
    captured = capsys.readouterr()
    assert "python" in captured.out.lower()


def test_dataframes_script(tmp_path, monkeypatch) -> None:
    """The DataFrames script should create a CSV file from JSON."""
    # Prepare a dummy JSON result
    result_path = tmp_path / "dummy.json"
    result_data = {
        "params": {},
        "a_coeffs": {},
        "lambda1": None,
        "windows": [],
        "eigenvalues": []
    }
    with open(result_path, "w", encoding="utf-8") as f:
        json.dump(result_data, f)
    # Monkeypatch the run_benchmark to just copy the dummy JSON
    def dummy_run_benchmark(example: str, Lmax: int, runs: int, out: str) -> None:
        import shutil
        shutil.copy(str(result_path), out)
    monkeypatch.setattr(run_S4_benchmark, "run_benchmark", dummy_run_benchmark)
    # Run the DataFrames script
    from scripts import DataFrames
    args = ["--example", "S4", "--Lmax", "10", "--runs", "1", "--out", str(tmp_path / "dummy_out.json")]
    monkeypatch.setattr("sys.argv", ["DataFrames.py"] + args)
    DataFrames.main()
    # Check that CSV was created
    csv_path = tmp_path / "dummy_out.csv"
    assert csv_path.exists()
