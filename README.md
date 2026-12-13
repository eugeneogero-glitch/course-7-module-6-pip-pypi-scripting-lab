# Automating Python Projects with Pip, PyPI & Scripting

- `lib/generate_log.py` fetches a post with `requests` and writes a dated log file.
- `task_cli.py` adds and completes user tasks using `argparse` and classes.

## Setup

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Usage

    python lib/generate_log.py
    python task_cli.py add-task Eugene "Finish lab"
    python task_cli.py complete-task Eugene "Finish lab"

## Tests

    pytest
