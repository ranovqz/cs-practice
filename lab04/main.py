import sys

from stats import average_by_city, parse_record, read_valid, warmest_city


def main() -> None:
    lines = sys.stdin.read().splitlines()

    records = read_valid(lines)
    error_count = 0
    for line in lines:
        if not line.strip():
            continue
        try:
            parse_record(line)
        except ValueError:
            error_count += 1

    print(len(records))
    print(error_count)

    if not records:
        print("0.0")
        return

    best = warmest_city(records)
    averages = average_by_city(records)
    print(f"{averages[best]:.1f}")


if __name__ == "__main__":
    main()
