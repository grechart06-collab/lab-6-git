import argparse


def greet(name):
    return f"Hello, {name}!"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", nargs="?", default="Git", help="name to greet")
    args = parser.parse_args()
    print(greet(args.name.strip() or "Git"))
