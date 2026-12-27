import unittest
from unittest.mock import patch

import requests

import main


class TestDomainChecker(unittest.TestCase):
    @patch("main.requests.get")
    def test_lookup_success(self, mock_get):
        mock_get.return_value.json.return_value = {
            "Answer": [{"type": 1, "data": "93.184.216.34"}]
        }
        self.assertEqual(main.get_ipv4("example.com"), ["93.184.216.34"])

    @patch("main.requests.get")
    def test_no_ipv6(self, mock_get):
        mock_get.return_value.json.return_value = {}
        self.assertEqual(main.get_ipv6("example.com"), [])

    def test_invalid_input(self):
        self.assertFalse(main.is_valid_domain("bukan domain"))

    @patch("main.requests.get", side_effect=requests.exceptions.ConnectionError)
    def test_api_failure(self, mock_get):
        self.assertIsNone(main.get_ipv4("example.com"))


if __name__ == "__main__":
    unittest.main()