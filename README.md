# Quote Generator

A polished Python CLI for fetching random quotes from an API, saving them to local cache, and managing favorites with SQLite.

## Features

- Fetch random quotes from an external API
- Fallback to cached quotes when the API is unavailable
- Save quotes as favorites
- List saved favorites in a clean terminal table
- Professional logging with structured CLI output
- Installable as a real command-line tool

## Installation

### From source

```bash
pip install -e .
```

### Build the package

```bash
pip install build
python -m build
```

This generates a distributable package inside `dist/`.

## Usage

After installation, use the CLI command:

```bash
quote-generator random
quote-generator favorite
quote-generator list
```

### Commands

#### `random`

Fetches a random quote from the API and saves it to cache.
If the API is unavailable, the app falls back to the latest cached quote.

```bash
quote-generator random
```

#### `favorite`

Saves the latest cached quote into the favorites database.

```bash
quote-generator favorite
```

#### `list`

Displays saved favorites.

```bash
quote-generator list
```

You can also limit the number of results:

```bash
quote-generator list --limit 5
```

## Configuration

The app supports environment-based configuration through a `.env` file in the project root.

Example:

```env
API_URL=https://dummyjson.com/quotes/random
TIMEOUT=5
```

### Environment variables

- `API_URL`: endpoint used to fetch quotes
- `TIMEOUT`: request timeout in seconds

## Project Structure

```text
quote-generator/
├── src/
│   └── quote_generator/
│       ├── __init__.py
│       ├── __main__.py
│       ├── api.py
│       ├── cache.py
│       ├── cli.py
│       ├── config.py
│       ├── storage.py
│       └── utils.py
├── tests/
├── pyproject.toml
├── README.md
├── LICENSE
└── .gitignore
```

## Development

Run the tests:

```bash
pip install pytest
pytest
```

Install the project in editable mode:

```bash
pip install -e .
```

## Packaging

This project is configured as an installable Python package using `pyproject.toml`.

Main entry point:

```toml
[project.scripts]
quote-generator = "quote_generator.cli:main"
```

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Author

Made by **rafikiii**.
