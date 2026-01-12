# Initializing the Project

This document outlines the steps taken to initialize the project using `uv`.

## Steps

1. **Initialize the `uv` project**:
   ```bash
   uv init --package .
   ```

2. **Add development dependencies**:
   ```bash
   uv add pytest --group dev
   ```

3. **Add documentation dependencies**:
   ```bash
   uv add mkdocs --group docs
   ```

4. **Create the directory structure**:
   ```bash
   mkdir -p src/aggregate_example_py/domain && touch src/aggregate_example_py/domain/__init__.py
   ```

## Result

The project is now initialized with the following structure:
- `pyproject.toml`: Configuration file for `uv`.
- `uv.lock`: Lock file for dependencies.
- `src/aggregate_example_py/domain/__init__.py`: Placeholder file for the domain layer.
