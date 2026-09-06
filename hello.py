#!/usr/bin/env python3
"""Print a greeting followed by the current timestamp."""

import argparse
from datetime import datetime


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a greeting and the current time.")
    parser.add_argument("--name", default="World", help="name to greet (default: World)")
    args = parser.parse_args()

    print(f"Hello, {args.name}!")
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    main()
