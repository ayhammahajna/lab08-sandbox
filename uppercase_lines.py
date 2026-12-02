from pathlib import Path


def main() -> None:
    with (
        Path("input.txt").open(encoding="utf-8", newline="") as source,
        Path("result.txt").open("w", encoding="utf-8", newline="") as result,
    ):
        for number, line in enumerate(source, start=1):
            result.write(f"{number}: {line.upper()}")


if __name__ == "__main__":
    main()
