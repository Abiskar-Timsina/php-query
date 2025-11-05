"""Test the Document."""

import pytest

from php_query import DomParser
from php_query.parsed_object.object import ParsedObject


class TestDomParser:
    """Class to check the DomParser."""

    def setup_method(self):
        """Pytest Hook that starts before each test."""
        with open("tests/test_html.html", "r") as f:
            self.html = f.read()

    def teardown(self):
        """Pytest Hook that's triggered after each test."""
        self.html = ""

    def test_valid_html(self):
        """Checking everything works when the html is valid."""
        _ = DomParser(self.html)

    def test_invalid_html(self):
        """Raise an error if the html is invalid."""
        with pytest.raises(ValueError):
            _ = DomParser("")

    def test_return_type(self):
        """Check for return type."""
        pq = DomParser(self.html)

        response = pq("title")

        assert type(pq) is DomParser
        assert type(response) is ParsedObject
