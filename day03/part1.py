from aocd import get_data


def main() -> None:
    points = get_data(day=3).splitlines()
    # print(points)
    rows = len(points)
    cols = len(points[0])
    count = 0

    for i in range(rows - 1):
        for j in range(cols - 1):

            if points[i][j] != "#":
                continue

            d = 1

            while i + d < rows and j + d < cols:

                if (points[i][j + d] == "#" and
                    points[i + d][j] == "#" and
                    points[i + d][j + d] == "#"):

                    count += 1

                d += 1

    print(f"Total squares found: {count}")


if __name__ == "__main__":
    main()
