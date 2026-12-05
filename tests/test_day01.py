import unittest
from unittest.mock import patch

from day01 import part1, part2


class TestDay01(unittest.TestCase):
    def test_parse_data(self):
        for part in (part1, part2):
            with self.subTest(part=part.__name__):
                self.assertEqual(part.parse_data("2\n-3\n5\n"), [2, -3, 5])
                self.assertEqual(part.parse_data(""), [])

    def test_part1_multiplies_most_frequent_numbers(self):
        data = "2\n2\n2\n3\n3\n5\n7\n7\n7\n7\n"
        with patch.object(part1, "get_data", return_value=data) as get_data:
            with patch("builtins.print") as print_mock:
                part1.main()

        get_data.assert_called_once_with(day=1)
        print_mock.assert_called_once_with(42)

    def test_part2_multiplies_least_frequent_numbers(self):
        data = "2\n2\n2\n3\n3\n5\n7\n7\n7\n7\n"
        with patch.object(part2, "get_data", return_value=data) as get_data:
            with patch("builtins.print") as print_mock:
                part2.main()

        get_data.assert_called_once_with(day=1)
        print_mock.assert_called_once_with(30)


if __name__ == "__main__":
    unittest.main()
