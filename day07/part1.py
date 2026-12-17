from aocd import get_data


Coordinate = tuple[float, float]


def find_location(data: str, target: str) -> Coordinate:
    instructions: dict[str, str] = {}
    for line in data.splitlines():
        if not line.strip():
            continue
        name, instruction = line.split(" is ", maxsplit=1)
        instructions[name] = instruction

    coordinates: dict[str, Coordinate] = {}
    def locate(name: str) -> Coordinate:
        if name in coordinates:
            return coordinates[name]

        instruction = instructions[name]
        if instruction.startswith("at "):
            x, y = map(int, instruction.removeprefix("at ").split(","))
            coordinate = (x, y)
        elif " from " in instruction:
            delta, base_name = instruction.split(" from ", maxsplit=1)
            dx, dy = map(int, delta.split(","))
            base_x, base_y = locate(base_name)
            coordinate = (base_x + dx, base_y + dy)
        else:
            _, endpoints = instruction.split("between ", maxsplit=1)
            left_name, right_name = endpoints.split(" and ", maxsplit=1)
            left_x, left_y = locate(left_name)
            right_x, right_y = locate(right_name)
            coordinate = (
                (left_x + right_x) / 2,
                (left_y + right_y) / 2,
            )

        coordinates[name] = coordinate
        return coordinate

    return locate(target)


def main() -> None:
    data = get_data(day=7)
    x, y = find_location(data, "SHOVEL")
    print(f"{str(x).removesuffix('.0')},{str(y).removesuffix('.0')}")


if __name__ == "__main__":
    main()
