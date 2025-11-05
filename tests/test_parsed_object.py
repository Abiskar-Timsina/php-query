"""Test the method for parsed objects."""

from php_query.document import DomParser
import pytest


class TestParsedObject:
    """Test various methods and behaviour of the ParsedObject."""

    def setup_method(self):
        """Pytest Hook that starts before each test."""
        with open("tests/test_html.html", "r") as f:
            self.html = f.read()
        self.pq = DomParser(self.html)

    def teardown(self):
        """Pytest Hook that's triggered after each test."""
        self.html = ""
        self.pq = None

    def test_single_count_selector(self):
        """Test the parsed object of selectors with multiple count."""
        all = self.pq("title")
        assert len(all) == 1

    def test_multi_count_selector(self):
        """Test the parsed object of selectors with multiple count."""
        all = self.pq("li")
        assert len(all) == 9

    def test_text_method(self):
        """Test valid selector and make sure we're getting all the text."""
        title = self.pq("title").text()
        assert title == "HTML Parsing Test Page"

    def test_text_method_resultset(self):
        """Test the text method on the a resultset object."""
        text = self.pq("li").text()
        validation_text = (
            "Section 1Section 2FormList item oneList item twoList"
            " item threeFirstSecondThird"
        )
        assert text == validation_text

    def test_attr_method(self):
        """Test the attr method."""
        href = self.pq("nav li:first-of-type a").attr("href")
        assert href == "#section1"

    def test_attr_method_multi_count_selector(self):
        """Test the attr method when the count is gt than 1."""
        href = self.pq("a")
        with pytest.raises(ValueError):
            href.attr("href")

    def test_parsed_object_iterator_text(self):
        """Test the behaviour of nested elements and text."""
        all = self.pq("nav li a")
        for each in all:
            text = each.text()
            assert text in "Section 1 Section 2 Form"

    def test_parsed_object_iterator_attr(self):
        """Test the behaviour of nested elements and attr."""
        all = self.pq("nav li a")
        for each in all:
            text = each.attr("href")
            assert text in "#section1 #section2 #form"

    def test_nested_parsed_object_text(self):
        """Test cases of nested selectors."""
        all = self.pq("nav li")
        valid_results = ("Section 1", "Section 2", "Form")
        for idx, each in enumerate(all):
            text = each["a"].text()
            assert text == valid_results[idx]

    def test_nested_parsed_object_attr(self):
        """Test cases of nested selectors."""
        all = self.pq("nav li")
        valid_results = ("#section1", "#section2", "#form")
        for idx, each in enumerate(all):
            text = each["a"].attr("href")
            assert text == valid_results[idx]
