import unittest
from unittest.mock import patch

from day05 import part1


class TestDay05InputErrors(unittest.TestCase):
    def test_invalid_button_stops_with_message(self):
        with self.assertRaisesRegex(SystemExit, r"Invalid button: \[wat\]"):
            part1.press(0, "wat")

    def test_valid_buttons_still_work(self):
        with patch.object(part1, "get_data", return_value="[9]"):
            with patch("builtins.print") as print_mock:
                part1.main()
        print_mock.assert_called_once_with(1107)
