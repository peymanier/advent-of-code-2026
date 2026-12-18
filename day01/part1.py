def main() -> int:
    lines = []
    with open("input.txt", 'r') as f:
        for line in f.readlines():
            lines.append(line.strip())

    print(lines)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
