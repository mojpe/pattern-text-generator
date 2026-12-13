# Pattern Text Generator

A small Python CLI application that generates natural-language text from a pattern of `S` (soft) and `T` (tough).

The numeric argument specifies how many times the entire pattern is repeated.

## Requirements

- Python 3.11+

Choose either [uv](https://docs.astral.sh/uv/getting-started/installation/) or pip to set up the project.

## Setup

### Option 1: Using uv (recommended)

Clone the repository:

```bash
git clone https://github.com/USERNAME/pattern-text-generator.git
cd pattern-text-generator
```

Install dependencies and create the virtual environment:

```bash
uv sync
```

Run the application:

```bash
uv run pattern-generator STS 4
```

Run the tests:

```bash
uv run pytest -v
```

### Option 2: Using Python and pip

If you don't have uv installed, you can use Python's built-in virtual environment support and pip.

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run the application:

```bash
pattern-generator STS 4
```

Run the tests:

```bash
python -m pytest -v
```

## Usage

The application accepts two positional arguments:

```bash
pattern-generator PATTERN COUNT
```

- `PATTERN`: A non-empty sequence containing uppercase `S` and `T` characters.
- `COUNT`: A positive integer specifying how many times the entire pattern is repeated.

Examples:

```bash
pattern-generator STS 4
pattern-generator STX 3
pattern-generator ST many
```

Example output:

```text
Soft, tough, soft, soft, tough, soft, tough, soft, soft, tough, soft, tough, soft, tough and soft.
```

Invalid input produces a descriptive error message.

## Tests

The test suite covers the text generation logic, input validation, and command-line interface.

Run all tests:

```bash
pytest -v
```