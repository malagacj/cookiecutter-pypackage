# ==========================
# CONFIGURATION
# ==========================
# Makefile for Python Development Environment

# Specify the shell to use
SHELL := /bin/bash

# Variables
VENV_DIR = .venv
PYTHON_VERSION = python{{ cookiecutter.python_version.split('.')[:2] | join('.') }}
BIN = $(VENV_DIR)/bin
USE_UV={% if cookiecutter.use_uv %}true{% else %}false{%endif%}

LINT_DIRECTORIES = ./{src,tests}

# Default goal
.DEFAULT_GOAL :=help


# ==========================
# SETUP STAGE
# ==========================

# Default target: setup everything
all: venv install

# Create a virtual environment
venv:
	@echo "🔹 Creating virtual environment in $(VENV_DIR)..."
	@if $(USE_UV); then \
	    uv venv; \
	else \
	    $(PYTHON_VERSION) -m venv $(VENV_DIR) \
	    && $(BIN)/pip install --upgrade pip; \
	fi
	@echo "✅ Virtual environment created."

# Install dependencies
install:
	@echo "🔹 Installing dependencies..."
	@if $(USE_UV); then \
	    uv sync --no-dev; \
	else \
	    $(BIN)/pip install -e .; \
	fi
	@echo "✅ Dependencies installed."

install_dev:
	@echo "🔹 Installing dev dependencies..."
	@if $(USE_UV); then \
	    uv sync --group dev; \
	else \
	    $(BIN)/pip install -r requirements-dev.txt; \
	fi
	@echo "✅ Dev dependencies installed."

# Set up
setup_dev:
	@echo "🔹 Setting up dev environment..."
	@if $(USE_UV); then \
	    uv run pre-commit install; \
	else \
	    $(BIN)/pre-commit install; \
	fi
	@echo "✅ Finished setting up dev environment."


# ==========================
# BUILD STAGE
# ==========================

# Build a Python package (assuming a pyproject.toml-based project)
build: install
	@echo "🔹 Building the package..."
	$(bin)/python -m build
	@echo "✅ Build completed."


# ==========================
# DEVELOPMENT STAGE
# ==========================

# Run tests with pytest
test:
	@echo "🔹 Running tests..."
	$(BIN)/pytest
	@echo "✅ Tests completed."

# Format with Ruff
format:
	@echo "🔹 Formatting the code with ruff..."
	$(BIN)/ruff check --no-cache pyproject.toml $(LINT_DIRECTORIES) --fix
	@echo "✅ Formatting with ruff completed."

# Lint with Ruff
lint:
	@echo "🔹 Linting the code with ruff..."
	$(BIN)/ruff check --no-cache pyproject.toml $(LINT_DIRECTORIES)
	@echo "✅ Linting with ruff completed."


# ==========================
# CLEANUP STAGE
# ==========================

# Remove virtual environment
clean:
	@echo "🔹 Removing virtual environment..."
	rm -rf $(VENV_DIR)
	@echo "✅ Virtual environment removed."

# Remove cache & compiled files
clean-pyc:
	@echo "🔹 Cleaning Python cache files..."
	find . -name '*.pyc' -delete
	find . -name '__pycache__' -delete
	@echo "✅ Python cache files removed."


.PHONY: all venv install install_dev build test format lint clean clean-pyc
