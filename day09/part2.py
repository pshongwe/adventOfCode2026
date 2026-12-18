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


def propagate_domains(
    board: list[str], domains: dict[tuple[int, int], set[str]]
) -> dict[tuple[int, int], set[str]] | None:
    height, width = len(board), len(board[0])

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

                    if board[neighbor_row][neighbor_col] == "#":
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
            if not viable:
                return None
            narrowed_domains[(row, col)] = viable

        if narrowed_domains == domains:
            return domains
        domains = narrowed_domains


def has_possible_connection(
    board: list[str],
    domains: dict[tuple[int, int], set[str]],
    position: tuple[int, int],
    direction: str,
) -> bool:
    row, col = position
    row_step, col_step, opposite = DIRECTIONS[direction]
    neighbor = row + row_step, col + col_step
    if (
        not (0 <= neighbor[0] < len(board) and 0 <= neighbor[1] < len(board[0]))
        or board[neighbor[0]][neighbor[1]] == "#"
    ):
        return False
    return any(direction in CONNECTIONS[shape] for shape in domains[position]) and any(
        opposite in CONNECTIONS[shape] for shape in domains[neighbor]
    )


def is_possible_graph_connected(
    board: list[str], domains: dict[tuple[int, int], set[str]]
) -> bool:
    if not domains:
        return False

    start = next(iter(domains))
    reached = {start}
    pending = [start]
    while pending:
        position = pending.pop()
        row, col = position
        for direction, (row_step, col_step, _) in DIRECTIONS.items():
            neighbor = row + row_step, col + col_step
            if (
                neighbor in domains
                and neighbor not in reached
                and has_possible_connection(board, domains, position, direction)
            ):
                reached.add(neighbor)
                pending.append(neighbor)
    return len(reached) == len(domains)


def has_closed_subcycle(
    board: list[str], domains: dict[tuple[int, int], set[str]]
) -> bool:
    forced_neighbors = {position: set() for position in domains}
    for row, line in enumerate(board):
        for col, tile in enumerate(line):
            position = row, col
            if tile == "#":
                continue
            for direction in ("E", "S"):
                row_step, col_step, opposite = DIRECTIONS[direction]
                neighbor = row + row_step, col + col_step
                if neighbor not in domains:
                    continue
                if all(
                    direction in CONNECTIONS[shape] for shape in domains[position]
                ) and all(
                    opposite in CONNECTIONS[shape] for shape in domains[neighbor]
                ):
                    forced_neighbors[position].add(neighbor)
                    forced_neighbors[neighbor].add(position)

    visited = set()
    for start in domains:
        if start in visited:
            continue
        component = {start}
        pending = [start]
        visited.add(start)
        while pending:
            position = pending.pop()
            for neighbor in forced_neighbors[position] - visited:
                visited.add(neighbor)
                component.add(neighbor)
                pending.append(neighbor)
        if len(component) < len(domains) and all(
            len(forced_neighbors[position]) == 2 for position in component
        ):
            return True
    return False


def is_single_circuit(
    domains: dict[tuple[int, int], set[str]],
) -> bool:
    if not domains:
        return False

    start = next(iter(domains))
    reached = {start}
    pending = [start]
    while pending:
        row, col = pending.pop()
        shape = next(iter(domains[(row, col)]))
        for direction in CONNECTIONS[shape]:
            row_step, col_step, _ = DIRECTIONS[direction]
            neighbor = row + row_step, col + col_step
            if neighbor in domains and neighbor not in reached:
                reached.add(neighbor)
                pending.append(neighbor)
    return len(reached) == len(domains)


def deduce_shapes(data: str) -> list[str]:
    board = data.splitlines()

    initial_domains = {
        (row, col): ({tile} if tile in CONNECTIONS else set(CONNECTIONS))
        for row, line in enumerate(board)
        for col, tile in enumerate(line)
        if tile != "#"
    }

    def search(
        domains: dict[tuple[int, int], set[str]],
    ) -> dict[tuple[int, int], set[str]] | None:
        domains = propagate_domains(board, domains)
        if domains is None:
            return None
        if not is_possible_graph_connected(board, domains) or has_closed_subcycle(
            board, domains
        ):
            return None

        unresolved = [
            (position, candidates)
            for position, candidates in domains.items()
            if len(candidates) > 1
        ]
        if not unresolved:
            return domains if is_single_circuit(domains) else None

        position, candidates = min(unresolved, key=lambda item: len(item[1]))
        for shape in sorted(candidates):
            next_domains = {cell: set(options) for cell, options in domains.items()}
            next_domains[position] = {shape}
            result = search(next_domains)
            if result is not None:
                return result
        return None

    solution = search(initial_domains)

    return [
        "".join(
            next(iter(solution[(row, col)])) if tile != "#" else tile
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