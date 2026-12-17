from collections import deque

from aocd import get_data


CALIBRATED_COORDINATES = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}


def build_graph(instructions: list[str]) -> dict[int, set[int]]:
    adjacent_lights = {}
    for instruction in instructions:
        light_id, connected_light_ids = instruction.split("-", maxsplit=1)
        light_id = int(light_id)
        adjacent_lights.setdefault(light_id, set())
        for connected_light_id in connected_light_ids.split(","):
            connected_light_id = int(connected_light_id)
            adjacent_lights[light_id].add(connected_light_id)
            adjacent_lights.setdefault(connected_light_id, set()).add(light_id)
    return adjacent_lights


def reconstruct_grid(
    adjacent_lights: dict[int, set[int]],
) -> dict[int, tuple[int, int]]:
    corners = [
        light for light, neighbors in adjacent_lights.items() if len(neighbors) == 2
    ]

    def distances(start: int) -> dict[int, int]:
        result = {start: 0}
        lights_to_visit = deque([start])
        while lights_to_visit:
            current = lights_to_visit.popleft()
            for neighbor in adjacent_lights[current]:
                if neighbor not in result:
                    result[neighbor] = result[current] + 1
                    lights_to_visit.append(neighbor)
        return result

    origin = corners[0]
    from_origin = distances(origin)

    other_corner = min(corners[1:], key=from_origin.__getitem__)
    width = from_origin[other_corner]
    from_other = distances(other_corner)

    coordinates = {}
    for light in adjacent_lights:
        twice_x = from_origin[light] - from_other[light] + width

        x = twice_x // 2
        coordinates[light] = (x, from_origin[light] - x)

    height = max(y for _, y in coordinates.values())

    for light_id, neighbors in adjacent_lights.items():
        x, y = coordinates[light_id]
        for neighbor in neighbors:
            neighbor_x, neighbor_y = coordinates[neighbor]
    return coordinates


def get_coordinates(
    adjacent_lights: dict[int, set[int]],
    light_id: int,
    calibrated_coordinates: dict[int, tuple[int, int]],
) -> tuple[int, int]:

    coordinates = reconstruct_grid(adjacent_lights)
    first_anchor = next(iter(calibrated_coordinates))
    matching_coordinates = set()
    for swap in (False, True):
        for x_sign in (-1, 1):
            for y_sign in (-1, 1):

                def transform(position: tuple[int, int]) -> tuple[int, int]:
                    x, y = position
                    if swap:
                        x, y = y, x
                    return x_sign * x, y_sign * y

                anchor_x, anchor_y = transform(coordinates[first_anchor])
                expected_x, expected_y = calibrated_coordinates[first_anchor]
                offset_x, offset_y = expected_x - anchor_x, expected_y - anchor_y
                if all(
                    (x + offset_x, y + offset_y) == expected
                    for anchor, expected in calibrated_coordinates.items()
                    for x, y in (transform(coordinates[anchor]),)
                ):
                    x, y = transform(coordinates[light_id])
                    matching_coordinates.add((x + offset_x, y + offset_y))
    return matching_coordinates.pop()


def main() -> None:
    adjacent_lights = build_graph(get_data(day=6).splitlines())
    x_coordinate, y_coordinate = get_coordinates(
        adjacent_lights, 2026, CALIBRATED_COORDINATES
    )
    print(f"{x_coordinate},{y_coordinate}")


if __name__ == "__main__":
    main()
