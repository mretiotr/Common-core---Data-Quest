import sys


def main() -> None:
    print("=== Command Quest ===")
    program_name: str = sys.argv[0]
    args: list[str] = sys.argv[1:]

    print(f"Program name: {program_name}")

    if not args:
        print("No arguments provided!")
        print(f"Total arguments: {len(sys.argv)}")
        return

    print(f"Arguments received: {len(args)}")
    for i, arg in enumerate(args, start=1):
        print(f"Argument {i}: {arg}")

    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Unexpected error: {e}")
