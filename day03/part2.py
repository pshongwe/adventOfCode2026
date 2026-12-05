from aocd import get_data


def main() -> None:
    points = get_data(day=3).splitlines()

    rows = len(points)
    cols = len(points[0])
    count = 0

    def has_tree(i, j):
        return 0 <= i < rows and 0 <= j < cols and points[i][j] == "#"

    for i in range(rows):
        for j in range(cols):

            if points[i][j] != "#":
                continue

            for di in range(rows - i):
                for dj in range(1, cols - j):

                    if (has_tree(i + di, j + dj) and has_tree(i + dj, j - di) and has_tree(i + di + dj, j + dj - di)):
                        count += 1

    print(f"Total squares found: {count}")


if __name__ == "__main__":
    main()