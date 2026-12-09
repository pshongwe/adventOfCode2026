import unittest
from unittest.mock import patch

from day05 import part1


class TestDay05Part1(unittest.TestCase):
    def test_example(self):
        self.assertEqual(part1.solve("[9] [*9] [/2] [1->9] [oct] [bksp]"), 4268)

    def test_buttons(self):
        cases = [
            (0, "3", 3),
            (3, "3", 33),
            (123, "*11", 1353),
            (118, "/7", 16),
            (101, "1->8", 808),
            (0, "0->8", 8),
            (101, "1->0", 0),
            (123, "oct", 173),
            (26, "bksp", 2),
            (2, "bksp", 0),
        ]
        for value, button, expected in cases:
            with self.subTest(value=value, button=button):
                self.assertEqual(part1.press(value, button), expected)

    def test_distinct_values_include_fewer_than_three_presses(self):
        self.assertEqual(part1.solve("[1] [*1]"), 123)

    def test_invalid_buttons(self):
        for data in ("", "9", "[wat]", "[/0]"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                part1.solve(data)

    def test_main(self):
        with patch.object(part1, "get_data", return_value="[9]") as get_data:
            with patch("builtins.print") as print_mock:
                part1.main()

        get_data.assert_called_once_with(day=5)
        print_mock.assert_called_once_with(1107)


if __name__ == "__main__":
    unittest.main()
