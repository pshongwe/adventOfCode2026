from collections import deque
from functools import lru_cache
from heapq import heappop, heappush
from itertools import count

from aocd import get_data


def minimum_instructions(region: str) -> int:
    grid = [line for line in region.splitlines() if line]
    walkable = {
        (row, column)
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile in ".@S"
    }
    starts = [
        (row, column)
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile == "@"
    ]
    shelters = [
        (row, column)
        for row, line in enumerate(grid)
        for column, tile in enumerate(line)
        if tile == "S"
    ]

    positions = {point: index for index, point in enumerate(sorted(walkable))}
    start_state = tuple(sorted(positions[point] for point in starts))
    shelter_positions = tuple(positions[point] for point in shelters)
    shelter_set = set(shelter_positions)
    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))

    neighbors = {}
    for point, index in positions.items():
        row, column = point
        neighbors[index] = tuple(
            positions.get((row + row_step, column + column_step), -1)
            for row_step, column_step in directions
        )

    distances_to_shelters = []
    for shelter in shelter_positions:
        distance = [-1] * len(positions)
        distance[shelter] = 0
        queue = deque([shelter])
        while queue:
            current = queue.popleft()
            for adjacent in neighbors[current]:
                if adjacent != -1 and distance[adjacent] == -1:
                    distance[adjacent] = distance[current] + 1
                    queue.append(adjacent)
        distances_to_shelters.append(distance)

    @lru_cache(maxsize=None)
    def lower_bound(state: tuple[int, ...]) -> int | None:
        best_for_mask = {0: 0}
        for position in state:
            next_best = {}
            for mask, longest_distance in best_for_mask.items():
                for shelter_index, distance in enumerate(distances_to_shelters):
                    steps = distance[position]
                    if mask & (1 << shelter_index) or steps == -1:
                        continue
                    new_mask = mask | (1 << shelter_index)
                    candidate = max(longest_distance, steps)
                    if candidate < next_best.get(new_mask, float("inf")):
                        next_best[new_mask] = candidate
            best_for_mask = next_best
        return min(best_for_mask.values()) if best_for_mask else None

    def advance(state: tuple[int, ...], direction_index: int) -> tuple[int, ...]:
        occupied = set(state)
        targets = [
            neighbors[position][direction_index]
            for position in state
        ]
        return tuple(
            sorted(
                target
                if target != -1 and target not in occupied
                else position
                for position, target in zip(state, targets)
            )
        )

    initial_estimate = lower_bound(start_state)

    queue = []
    sequence = count()
    heappush(queue, (initial_estimate, 0, next(sequence), start_state))
    best_cost = {start_state: 0}

    while queue:
        _, negative_cost, _, state = heappop(queue)
        cost = -negative_cost
        if cost != best_cost[state]:
            continue
        if all(position in shelter_set for position in state):
            return cost

        for direction_index in range(len(directions)):
            next_state = advance(state, direction_index)
            next_cost = cost + 1
            if next_state == state or next_cost >= best_cost.get(next_state, float("inf")):
                continue
            estimate = lower_bound(next_state)
            if estimate is not None:
                best_cost[next_state] = next_cost
                heappush(
                    queue,
                    (next_cost + estimate, -next_cost, next(sequence), next_state),
                )

def calculate_totals(data: str) -> tuple[list[int], int]:
    region_costs = [
        minimum_instructions(region)
        for region in data.strip().split("\n\n")
        if region.strip()
    ]
    product = 1
    for cost in region_costs:
        product *= cost
    return region_costs, product


def main() -> None:
    data = get_data(day=10)
    region_costs, product = calculate_totals(data)
    print(f"Region minimums: {region_costs}")
    print(f"Product: {product}")


if __name__ == "__main__":
    main()
