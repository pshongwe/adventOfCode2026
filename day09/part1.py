from aocd import get_data

CONNECTIONS = {
    "|": frozenset(("N", "S")),
    "-": frozenset(("E", "W")),
    "F": frozenset(("S", "E")),
    "7": frozenset(("S", "W")),
    "L": frozenset(("N", "E")),
    "J": frozenset(("N", "W")),
}
BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = {
    "N": (-1, 0, "S"),
    "E": (0, 1, "W"),
    "S": (1, 0, "N"),
    "W": (0, -1, "E"),
}


def deduce_shapes(data: str) -> list[str]:
    board = data.splitlines()

    height, width = len(board), len(board[0])
    domains = {
        (row, col): ({tile} if tile in CONNECTIONS else set(CONNECTIONS))
        for row, line in enumerate(board)
        for col, tile in enumerate(line)
        if tile != "#"
    }

    while True:
        narrowed_domains: dict[tuple[int, int], set[str]] = {}
        for (row, col), candidates in domains.items():
            viable = set()
            for shape in candidates:
                for direction, (row_step, col_step, opposite) in DIRECTIONS.items():
                    neighbor_row, neighbor_col = row + row_step, col + col_step
                    connects = direction in CONNECTIONS[shape]
                    if not (0 <= neighbor_row < height and 0 <= neighbor_col < width):
                        if connects:
                            break
                        continue

                    neighbor = board[neighbor_row][neighbor_col]
                    if neighbor == "#":
                        if connects:
                            break
                        continue

                    neighbor_candidates = domains[(neighbor_row, neighbor_col)]
                    if not any(
                        (opposite in CONNECTIONS[neighbor_shape]) == connects
                        for neighbor_shape in neighbor_candidates
                    ):
                        break
                else:
                    viable.add(shape)

            narrowed_domains[(row, col)] = viable

        if narrowed_domains == domains:
            break
        domains = narrowed_domains

    return [
        "".join(
            next(iter(domains[(row, col)]))
            if tile != "#" and len(domains[(row, col)]) == 1
            else tile
            for col, tile in enumerate(line)
        )
        for row, line in enumerate(board)
    ]


def print_time(board: list[str]) -> int:
    return sum(
        BASE_TIMES[tile] * (1 + row + 1000 * col)
        for row, line in enumerate(board)
        for col, tile in enumerate(line)
        if tile in BASE_TIMES
    )


def main() -> None:
    board = deduce_shapes(get_data(day=9))
    print(print_time(board))


if __name__ == "__main__":
    main()
