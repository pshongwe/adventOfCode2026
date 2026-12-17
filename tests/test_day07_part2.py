import unittest
from unittest.mock import patch

from day07 import part2


class TestDay07Part2(unittest.TestCase):
    def test_resolves_referenced_unknown_x(self):
        data = """A is at 2,4
FKN is at 8,12
FKN is between A and X
"""

        self.assertEqual(part2.find_location(data, "X"), (14.0, 20.0))

    def test_main_prints_x_coordinates(self):
        data = """A is at 2,4
FKN is at 8,12
FKN is between A and X
"""
        with (
            patch.object(part2, "get_data", return_value=data) as get_data,
            patch("builtins.print") as print_mock,
        ):
            part2.main()

        get_data.assert_called_once_with(day=7)
        print_mock.assert_called_once_with("14,20")


if __name__ == "__main__":
    unittest.main()
