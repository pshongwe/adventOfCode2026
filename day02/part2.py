from aocd import get_data

COLORS = "roygbv"
COLORS_TOTAL = len(COLORS)


def main() -> None:
    points = get_data(day=2)
    way = len(points)

    remaining = {c: points.count(c) for c in COLORS}

    count = i = j = 0
    color_pos = j % COLORS_TOTAL

    while i < way:
        cur = COLORS[color_pos]

        for offset in range(COLORS_TOTAL):
            p = COLORS[(color_pos - offset) % COLORS_TOTAL]

            if remaining[p] > 0:
                remaining[p] -= 1
                break

        index_t = COLORS.index(p)
        diff = index_t - color_pos

        count += (diff - 1) % COLORS_TOTAL + 1

        j += diff
        color_pos = j % COLORS_TOTAL
        i += 1

    print(count)


if __name__ == "__main__":
    main()