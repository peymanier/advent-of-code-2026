import heapq


def count_numbers(numbers: list[int]) -> dict[int, int]:
    counts = {}
    for number in numbers:
        if number in counts:
            counts[number] += 1
        else:
            counts[number] = 0

    return counts


def main() -> int:
    lines = []
    with open("input.txt", 'r') as f:
        for line in f.readlines():
            lines.append(line.strip())

    numbers = []
    for line in lines:
        number = int(line)
        numbers.append(number)

    heap = []
    for number, count in count_numbers(numbers).items():
        heapq.heappush(heap, (-1 * count, number))

    result = 1
    for _ in range(3):
        _, number = heapq.heappop(heap)
        result *= number

    print(result)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
