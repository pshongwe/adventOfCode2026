import unittest
from unittest.mock import patch

from day06 import part2
from day06.part2 import CALIBRATED_COORDINATES, build_graph, get_coordinates


SAMPLE = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""


class TestDay06Part2(unittest.TestCase):
    def test_example_and_lights_with_ambiguous_distances(self):
        graph = build_graph(SAMPLE.splitlines())
        anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        for light_id, expected in ((7, (12, 22)), (4, (10, 20)), (6, (11, 21))):
            with self.subTest(light_id=light_id):
                self.assertEqual(get_coordinates(graph, light_id, anchors), expected)

    def test_thirteen_matching_anchor_distances(self):
        ids = {position: light for light, position in CALIBRATED_COORDINATES.items()}
        ids[(62, 65)] = 2026
        next_id = 3000
        for x in range(71):
            for y in range(71):
                if (x, y) not in ids:
                    ids[(x, y)] = next_id
                    next_id += 1

        graph = {light: set() for light in ids.values()}
        for (x, y), light in ids.items():
            for neighbor_position in ((x + 1, y), (x, y + 1)):
                if neighbor_position in ids:
                    neighbor = ids[neighbor_position]
                    graph[light].add(neighbor)
                    graph[neighbor].add(light)

        self.assertEqual(
            get_coordinates(graph, 2026, CALIBRATED_COORDINATES), (62, 65)
        )

    def test_inconsistent_calibration_is_rejected(self):
        graph = build_graph(SAMPLE.splitlines())
        with self.assertRaises(ValueError):
            get_coordinates(graph, 7, {1: (11, 20), 2: (99, 99), 3: (12, 20)})

    def test_main_prints_coordinates(self):
        anchors = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        data = SAMPLE.replace("7", "2026")
        with (
            patch.object(part2, "get_data", return_value=data) as get_data,
            patch.object(part2, "CALIBRATED_COORDINATES", anchors),
            patch("builtins.print") as print_mock,
        ):
            part2.main()
        get_data.assert_called_once_with(day=6)
        print_mock.assert_called_once_with("12,22")


if __name__ == "__main__":
    unittest.main()
