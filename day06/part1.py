from collections import deque

from aocd import get_data


def main() -> None:
#     data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3""".splitlines()
    instructions = get_data(day=6).splitlines()
    # print(instructions)
    adjacent_lights = {}
    for instruction in instructions:
        light_id, connected_light_ids = instruction.split('-', maxsplit=1)
        light_id = int(light_id)
        adjacent_lights.setdefault(light_id, set())
        for connected_light_id in connected_light_ids.split(','):
            connected_light_id = int(connected_light_id)
            adjacent_lights[light_id].add(connected_light_id)
            adjacent_lights.setdefault(connected_light_id, set()).add(light_id)

    farthest_distance_by_light = {}
    for starting_light_id in adjacent_lights:
        distance_by_light = {starting_light_id: 0}
        lights_to_visit = deque([starting_light_id])
        while lights_to_visit:
            current_light_id = lights_to_visit.popleft()
            for adjacent_light_id in adjacent_lights[current_light_id]:
                if adjacent_light_id not in distance_by_light:
                    distance_by_light[adjacent_light_id] = (
                        distance_by_light[current_light_id] + 1
                    )
                    lights_to_visit.append(adjacent_light_id)

        farthest_distance_by_light[starting_light_id] = max(distance_by_light.values())

    smallest_farthest_distance = min(farthest_distance_by_light.values())
    center_light_ids = [
        light_id
        for light_id, farthest_distance in farthest_distance_by_light.items()
        if farthest_distance == smallest_farthest_distance
    ]

    print(center_light_ids[0])


if __name__ == "__main__":
    main()
