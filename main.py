#! .direnv/python-3.14/bin/python3
import argparse
import importlib


def get_input(day: str) -> str:
    with open(f"day{day}/input.txt", "r") as f:
        return f.read().strip()


def main():
    argparser = argparse.ArgumentParser(description="Advent of Code tool")
    argparser.add_argument("day", type=str, help="Day of the challenge (e.g., '1A', '2B', etc.)")
    args = argparser.parse_args()
    print(f"Running Advent of Code for Day {args.day}")
    day = args.day[:-1]
    module = importlib.import_module(f"day{day}.day{day}")
    result = module.a(get_input(day)) if args.day[-1].upper() == "A" else module.b(get_input(day))
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
