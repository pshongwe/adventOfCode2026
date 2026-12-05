from aocd import get_data

COLORS = "roygbv"
COLORS_TOTAL = len(COLORS)


def main() -> None:
    points = get_data(day=2)
    # print(points)
    way = len(points)

    count = i = j = 0
    color_pos = j%COLORS_TOTAL

    while i < way:
        cur = COLORS[color_pos]
        p = points[i]
        index_t = COLORS.index(p)
        diff = index_t - color_pos
        # print(diff)

        count += (diff - 1) % COLORS_TOTAL + 1
        
        j += diff
        color_pos = j%COLORS_TOTAL
        i += 1

    print(count)

if __name__ == "__main__":
    main()
