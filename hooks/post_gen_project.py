import os
import subprocess

from pathlib import Path
import sys


# Read the Python version from the template
use_uv = {{ cookiecutter.use_uv }}
dev_mode = {{ cookiecutter.dev_mode }}
python_version = "{{ cookiecutter.python_version }}"
raw_path = Path(r"{{ cookiecutter._template }}")

print(f"use_uv: {use_uv}")
print(f"dev_mode: {dev_mode}")
print(f"python_version: {python_version}")
print(f"raw_path: {raw_path}")

if not use_uv:
    template_path = raw_path if raw_path.is_absolute() else Path.home() / raw_path
    sys.path.insert(0, str(template_path))

    from hooks._generate_requirements import generate_requirements_files


def main():
    if not use_uv and dev_mode:
        generate_requirements_files(python_version)

    # Initialize Git if not already done
    if not os.path.exists(".git"):
        subprocess.run(["git", "init"], check=True)

    # Create uv virtual environment
    subprocess.run(["make", "venv"], check=True)

    if dev_mode:
        subprocess.run(["make", "install_dev"], check=True)
        subprocess.run(["make", "setup_dev"], check=True)

main()

"""
# Check if pyenv is installed and set the correct Python version
#if subprocess.run(["command", "-v", "pyenv"], capture_output=True, text=True).stdout.strip():
#    subprocess.run(["pyenv", "local", python_version], check=True)

# Install dependencies if pyproject.toml exists
#if os.path.exists("pyproject.toml"):
#    subprocess.run(["uv", "pip", "install", "."], check=True)
subprocess.run(["make", "install"], check=True)

#print(f"✅ Git, Python {python_version} (via pyenv), and uv virtual environment initialized!")
"""
