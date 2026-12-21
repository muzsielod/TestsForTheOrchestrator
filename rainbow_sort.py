"""Sort color names in the conventional rainbow order."""

from typing import Iterable, List


RAINBOW_ORDER = (
    "Red",
    "Orange",
    "Yellow",
    "Green",
    "Blue",
    "Indigo",
    "Violet",
)

_COLOR_MAP = {
    color.lower(): index
    for index, color in enumerate(RAINBOW_ORDER)
}


def rainbow_sort(colors: Iterable[str]) -> List[str]:
    """Return colors in rainbow order, case-insensitively.

    Unrecognized color names are placed after the seven rainbow colors.
    Python's sort is stable, so unknown colors retain their input order,
    as do entries that differ only by letter case.
    """
    return sorted(
        colors,
        key=lambda color: _COLOR_MAP.get(color.lower(), float("inf")),
    )
