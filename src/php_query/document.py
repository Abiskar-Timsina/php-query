"""The parser object that returns the ParsedObject."""

from bs4 import BeautifulSoup

from php_query.parsed_object import ParsedObject


class DomParser:
    """Class to attach the HTML content and run css parsers against it."""

    def __init__(self, html: str) -> None:
        """Initialize the Parser.

        Params:
            - html (str): The HTML content to parse
        """
        if not html:
            raise ValueError("HTML content cannot be empty.")
        self.html = BeautifulSoup(html, features="html.parser")

    def __call__(self, selector: str) -> "ParsedObject":
        """Search selectors against the parsed HTML."""
        if not selector:
            raise RuntimeError("selector cannot be empty")
        return ParsedObject(self.html.select(selector))
