from pathlib import Path
import subprocess
import tempfile
import textwrap
from typing import List

from hooks._venv_utils import create_compile_venv, remove_venv


def install_dependencies(python_exec: Path):
    """Install the packages required to read dependency groups.

    Args:
        python_exec: Path to the Python executable inside the target venv.
    """
    packages = ["dependency-groups", "tomli"]
    subprocess.run(
        [str(python_exec), "-m", "pip", "install", "--quiet", *packages],
        check=True
    )
    print(f"{packages} installed")


def get_groups(python_exec: Path):
    """Return the dependency group names declared in pyproject.toml.

    Args:
        python_exec: Path to the Python executable used to run the
            inline script that reads pyproject.toml.

    Returns:
        List of dependency group names, in the order they appear in
        the [dependency-groups] table.
    """
    code = textwrap.dedent("""
    import tomli
    with open('pyproject.toml', 'rb') as f:
        data = tomli.load(f)
    groups = list(data.get('dependency-groups', {}).keys())
    print('\\n'.join(groups))
    """
    )
    result = subprocess.run(
        [str(python_exec), "-c", code],
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout.strip().splitlines()


def create_requirements_files(python_exec: Path, groups: List[str]):
    """Write one requirements-<group>.txt file per dependency group.

    Args:
        python_exec: Path to the Python executable used to resolve
            each dependency group.
        groups: Dependency group names to export.
    """
    for group in groups:
        filename = f"requirements-{group}.txt"
        with open(filename, "w") as f:
            subprocess.run(
                [str(python_exec), "-m", "dependency_groups", group],
                stdout=f,
                check=True
            )
        print(f"{filename} created!")


def generate_requirements_files(python_version: str):
    """Generate per-group requirements files for a given Python version.

    Creates a temporary venv for the requested Python version, installs
    the tooling needed to read dependency groups, exports each group to
    its own requirements-<group>.txt file, and then tears the venv down.

    Args:
        python_version: Python version string (e.g. "3.11.4"); only the
            major.minor components are used to select the interpreter.
    """
    venv_dir = Path(tempfile.mkdtemp())
    exec_version = ".".join(python_version.split(".")[:2])
    python_exec = create_compile_venv(venv_dir, f"python{exec_version}")
    install_dependencies(python_exec)
    groups = get_groups(python_exec)
    create_requirements_files(python_exec, groups)
    remove_venv(venv_dir)
