from pathlib import Path
import shutil
import subprocess
import sys


def create_compile_venv(venv_dir: Path, python_executable: str = sys.executable) -> Path:
    """Create an isolated venv (optionally with a specific Python version)."""

    try:
        subprocess.run(
            [python_executable, "-m", "venv", str(venv_dir)],
            check=True
        )
        print(f"Created temporary venv in ({venv_dir})")
    except FileNotFoundError:
        print(
            f"Failed creating temporary venv in ({venv_dir}). "
            f"Executable for {python_executable} not found"
        )
        remove_venv(venv_dir)
        raise

    v_python_exec = venv_dir / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")

    try:
        subprocess.run(
            [str(v_python_exec), "-m", "pip", "install", "--quiet", "--upgrade", "pip"],
            check=True
        )
        print(f"Pip upgraded")
    except subprocess.CalledProcessError:
        remove_venv(venv_dir)
        raise
    return v_python_exec


def remove_venv(venv_dir: Path) -> None:
    shutil.rmtree(venv_dir, ignore_errors=True)
    print(f"Removed temporary venv in ({venv_dir})")
