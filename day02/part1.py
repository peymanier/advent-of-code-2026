def calc_distance(start: str, end: str) -> int:
    letters = ["r", "o", "y", "g", "b", "v"]
    if start not in letters or end not in letters:
        raise ValueError("start and end must be in letters")

    start_index = letters.index(start)
    curr_index = (start_index + 1) % len(letters)
    distance = 1
    while True:
        char = letters[curr_index]
        if char == end:
            return distance

        distance += 1
        curr_index = (curr_index + 1) % len(letters)


def main() -> int:
    with open("input.txt") as f:
        puzzle = f.read()

    total_distance = 0
    start = "r"
    for char in puzzle:
        total_distance += calc_distance(start, char)
        start = char

    print(total_distance)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
