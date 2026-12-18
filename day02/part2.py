def count_letters(letters: str) -> dict[str, int]:
    counts = {}
    for l in letters:
        if l in counts:
            counts[l] += 1
        else:
            counts[l] = 1

    return counts


def main() -> int:
    with open("input.txt") as f:
        puzzle = f.read()

    letters = ["r", "o", "y", "g", "b", "v"]

    counts = count_letters(puzzle)
    counts["r"] += 1

    total_distance = 0
    for _, count in counts.items():
        total_distance += len(letters) * (count - 1)

    remaining_letters = set(counts)

    i = 1
    start = "r"
    while remaining_letters:
        start_index = letters.index(start)
        curr_index = (start_index - i) % len(letters)
        distance = -i % len(letters)

        end = letters[curr_index]
        if end not in remaining_letters:
            i += 1
            continue

        remaining_letters.remove(start)
        start = end
        total_distance += distance
        i = 1

    print(total_distance)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
