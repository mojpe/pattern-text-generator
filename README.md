# Pattern Text Generator

A small Python command-line application that generates natural-language text from a repeating pattern of `S` and `T` characters.

- `S` represents **soft**
- `T` represents **tough**

The pattern repeats as necessary until the requested number of words has been generated.

## Requirements

- Python 3.11 or later
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Installation

### Using uv

Clone the repository and navigate to the project directory:

```bash
git clone https://github.com/YOUR_USERNAME/pattern-text-generator.git
cd pattern-text-generator
```

Install the project and development dependencies:

```bash
uv sync --extra dev
```

### Using pip

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Usage

Run the application with a pattern and the desired number of words:

```bash
uv run pattern-generator PATTERN COUNT
```

For example:

```bash
uv run pattern-generator STS 4
```

Output:

```text
Soft, tough, soft and soft.
```

The count specifies the total number of words to generate, not the number of times to repeat the entire pattern.

The pattern cycles when the requested count exceeds its length.

### Input validation

- The pattern must be a non-empty string containing only uppercase `S` and `T` characters.
- The count must be a positive integer.

Invalid input produces an error message.

## Running tests

Run the test suite:

```bash
uv run pytest -v
```

Run tests with branch coverage:

```bash
uv run pytest --cov=pattern_generator --cov-branch --cov-report=term-missing
```

## Code quality

Check code quality with Ruff:

```bash
uv run ruff check .
```

Check formatting:

```bash
uv run ruff format --check .
```

Automatically fix linting and formatting issues:

```bash
uv run ruff check . --fix
uv run ruff format .
```

## Project structure

```text
pattern-text-generator/
├── pattern_generator/
│   ├── __init__.py
│   ├── generator.py
│   └── cli.py
├── tests/
│   ├── test_generator.py
│   └── test_cli.py
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── README.md
```