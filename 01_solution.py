from collections import defaultdict


CATALOG = defaultdict(int)
FILENAME = "advent_data"


def get_data():
    with open(FILENAME, "r") as f:
        return f.read()


def main():
    for row in get_data().split():
        CATALOG[row] += 1
    sorted_data = [int(k) for k, _ in sorted(CATALOG.items(), key=lambda item: item[1], reverse=True)]
    print(f"Most: {sorted_data[0] * sorted_data[1] * sorted_data[2]}")
    print(f"Least: {sorted_data[-1] * sorted_data[-2] * sorted_data[-3]}")


if __name__ == "__main__":
    main()
