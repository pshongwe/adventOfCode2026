from aocd import get_data


Coordinate = tuple[float, float]


def format_coordinate(value: float) -> str:
    return str(value).removesuffix(".0")


def find_location(data: str, target: str) -> Coordinate:
    instructions: list[tuple[str, str]] = []
    variables: set[str] = {target}

    for line in data.splitlines():
        if not line.strip():
            continue
        name, instruction = line.split(" is ", maxsplit=1)
        instructions.append((name, instruction))
        variables.add(name)

        if instruction.startswith("at "):
            continue
        if " from " in instruction:
            _, base_name = instruction.split(" from ", maxsplit=1)
            variables.add(base_name)
        else:
            _, endpoints = instruction.split("between ", maxsplit=1)
            left_name, right_name = endpoints.split(" and ", maxsplit=1)
            variables.update((left_name, right_name))

    variable_names = sorted(variables)
    variable_index = {name: index for index, name in enumerate(variable_names)}

    def solve_axis(axis: int) -> float:
        rows: list[list[float]] = []

        for name, instruction in instructions:
            row = [0.0 for _ in range(len(variable_names) + 1)]

            if instruction.startswith("at "):
                value = int(instruction.removeprefix("at ").split(",")[axis])
                row[variable_index[name]] = 1.0
                row[-1] = float(value)
            elif " from " in instruction:
                delta, base_name = instruction.split(" from ", maxsplit=1)
                value = int(delta.split(",")[axis])
                row[variable_index[name]] = 1.0
                row[variable_index[base_name]] = -1.0
                row[-1] = float(value)
            else:
                _, endpoints = instruction.split("between ", maxsplit=1)
                left_name, right_name = endpoints.split(" and ", maxsplit=1)
                row[variable_index[name]] = 2.0
                row[variable_index[left_name]] = -1.0
                row[variable_index[right_name]] = -1.0

            rows.append(row)

        pivot_row = 0
        pivot_columns: list[int] = []
        for column in range(len(variable_names)):
            pivot = next(
                (row for row in range(pivot_row, len(rows)) if abs(rows[row][column]) > 1e-12),
                None,
            )
            if pivot is None:
                continue

            rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
            divisor = rows[pivot_row][column]
            rows[pivot_row] = [value / divisor for value in rows[pivot_row]]

            for row in range(len(rows)):
                if row == pivot_row or not rows[row][column]:
                    continue
                multiplier = rows[row][column]
                rows[row] = [
                    rows[row][index] - multiplier * rows[pivot_row][index]
                    for index in range(len(variable_names) + 1)
                ]

            pivot_columns.append(column)
            pivot_row += 1

        target_column = variable_index[target]
        row = pivot_columns.index(target_column)
        return rows[row][-1]

    return solve_axis(0), solve_axis(1)


def main() -> None:
    data = get_data(day=7)
    x, y = find_location(data, "X")
    print(f"{format_coordinate(x)},{format_coordinate(y)}")


if __name__ == "__main__":
    main()
