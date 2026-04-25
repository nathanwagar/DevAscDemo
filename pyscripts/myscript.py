"""Basic Python script scaffold.

Usage:
    python myscript.py --name Alice
"""

from __future__ import annotations

import argparse


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="A simple Python script scaffold.")
    parser.add_argument(
        "--name",
        default="World",
        help="Name to greet.",
    )
    return parser.parse_args()


def greet(name: str) -> str:
    """Return a greeting for the provided name."""
    return f"Hello, {name}!"


def main() -> int:
    """Main entry point for the script."""
    args = parse_args()
    message = greet(args.name)
    print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
