"""Implementation for the parsed object class."""

from typing import Iterable, List, Union

from bs4.element import ResultSet, Tag


class _ParsedResultSet:
    def __init__(self, result_set: ResultSet) -> None:
        self.result_set = result_set

    def text(self) -> Union[None, str]:
        return "".join([x.get_text() for x in self.result_set]) or None

    def attr(self, attribute: str) -> None:
        if len(self.result_set) == 1:
            return ParsedObject(self.result_set[0]).attr(attribute)

        raise ValueError(
            f"Cannot select attributes from type {self.__class__.__name__},"
            " when the size of the object is gt than 1."
            " Try iterating through it instead"
        )

    def select(self, selector: str) -> None:
        if len(self.result_set) == 1:
            return self.result_set[0].select(selector)

        raise ValueError(
            f"Cannot traverse through Object of type {self.__class__.__name__}."
            " When the size of the object is gt than 1."
            " Try iterating through it instead"
        )

    def __len__(self):
        return len(self.result_set)

    def __iter__(self):
        for each in self.result_set:
            yield ParsedObject(each)


class _ParsedTag:
    def __init__(self, tag: Tag) -> None:
        self.tag = tag

    def text(self) -> Union[None, str]:
        return self.tag.get_text() or None

    def attr(self, attribute: str) -> Union[str, None]:
        return self.tag.get(attribute, None)

    def select(self, selector: str) -> "ParsedObject":
        return self.tag.select(selector)

    def __len__(self):
        return 1

    def __iter__(self):
        raise TypeError(
            f"Object of type `{self.__class__.__name__}` is not iterable."
        )


class ParsedObject:
    """ParsedObject Implementation.

    Class that represents and provides abstraction for the results from
    the beautiful soup results.
    """

    def __init__(self, result: Union[ResultSet, Tag]) -> None:
        """Initialize the ParsedObject class."""
        if isinstance(result, ResultSet):
            self.obj = _ParsedResultSet(result)
        elif isinstance(result, Tag):
            self.obj = _ParsedTag(result)
        else:
            raise TypeError(
                f"Cannot create an ParsedObject of type `{type(result)}`"
            )

    def attr(self, attribute: str) -> Union[None, str]:
        """Get the attribute from the object."""
        return self.obj.attr(attribute)

    def text(self, clean: bool = True) -> Union[str, List[str], None]:
        """Get the text from the object.

        - Returns str/None for a single Tag.
        - Returns List[str] for a ResultSet.
        """
        raw_result = self.obj.text()

        if clean and raw_result:
            cleaned_text = raw_result.strip()
            return cleaned_text if cleaned_text else None

        return None

    def __len__(self) -> int:
        """Return the length of the object."""
        return len(self.obj)

    def __iter__(self) -> Iterable["ParsedObject"]:
        """Iterate through each object."""
        return iter(self.obj)

    def __getitem__(self, selector: str) -> "ParsedObject":
        """Traverse through the DOM tree."""
        if not selector:
            raise RuntimeError("selector cannot be empty")
        return ParsedObject(self.obj.select(selector))
