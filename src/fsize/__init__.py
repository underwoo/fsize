# -*- coding: utf-8 -*-
"""FSize is a class to represent file and other computer-based sizes.

This module provides a class to represent file sizes in bytes, with
conversion capabilities to other units (KiB, MiB, GiB, TiB, PiB, EiB or
KB, MB, GB, TB, PB, EB). The class is a subclass of float and can be
used in mathematical operations. It also provides a way to format the
size in a human-readable way, with options for grouping and alignment.

Format
------

The FSize class can be formatted using most of the same options as the
built-in float type.  However, FSize is always positive, and the format
can contain the SI (International System of Units) prefixes for binary
prefixes (KiB, MiB, GiB, TiB, PiB, EiB) or decimal prefixes (KB, MB,
GB, TB, PB, EB) to convert the number to those units.

Examples
--------

1. Set the file size of two files, and compare them:
    >>> from fsize import FSize
    >>> file1 = FSize(1024, "KiB")
    >>> file2 = FSize(1, "MiB")
    >>> file1 == file2
    True
2. Format the file size in MB:
    >>> file1 = FSize(1.2e6, "B")
    >>> print(f"{file1:2M} MB")
    1.1 MB
3. Convert a number from GiB to KiB:
    >>> value = FSize(1, "GiB")
    >>> value.to_k()
    1048576.0
"""

import math
import re
from typing import Any

__all__ = ["FSize"]

__version__ = "0.6.1"

_UNIT_POWERS: "dict[str, int]" = {
    "B": 0,
    "K": 1,
    "M": 2,
    "G": 3,
    "T": 4,
    "P": 5,
    "E": 6,
}

_RE_STR_UNITS = re.compile(r"(?:[KkMmGgTtPpEe]i?)?[Bb][ \t]*\Z")
_RE_UNITS = re.compile(r"(?:([KkMmGgTtPpEe])(i)?)?[Bb]\Z")
_RE_FORMAT_SPEC = re.compile(
    r"^(?:(?P<fill>.)??(?P<align>[<>^])?)"
    r"(?P<width>\d+)?(?P<grouping>[_,])?"
    r"(?P<unit>[KkMmGgTtPpEe])?(?P<i>i)?(?P<b>[Bb])?$"
)

# Cap on the format-spec width: large widths force a correspondingly
# large string allocation (CWE-400), so reject anything past a size no
# real terminal or report would plausibly need.
_MAX_FORMAT_WIDTH = 1000


def _canonical_units(match: "re.Match[str]") -> str:
    """Return the canonical spelling of units matched by _RE_UNITS.

    Args:
        match (re.Match): A match object from _RE_UNITS.

    Returns:
        str: The canonical form, e.g. "KiB", "MB", or "B".
    """
    if match[1] is None:
        return "B"
    return match[1].upper() + ("i" if match[2] else "") + "B"


class FSize(float):
    """Represents a file size in bytes.

    A class to represent file sizes in bytes, with conversion capabilities to
    other units (KiB, MiB, GiB, TiB, PiB, EiB or KB, MB, GB, TB, PB, EB).
    """

    _convert: float

    def __new__(cls, value: Any, units: str = "B") -> "FSize":
        """Create a new FSize instance.

        Create a new FSize instance, which is a subclass of float. The value is
        converted to bytes based on the units given. The default unit is
        Bytes ("B").

        Args:
            value (Any): The size of a file or file system.  A string may
                contain anything float() accepts, optionally followed by
                units (e.g. "1.5 GiB" or "1e6 KB").
            units (str): The units of the value. Can be "KiB", "MiB", "GiB",
                "TiB", "PiB", "EiB" or "KB", "MB", "GB", "TB", "PB", "EB".
                The default is "B" (Bytes).

        Raises:
            ValueError: If the value cannot be converted, is negative or
                non-finite, if the units are unknown, or if units in the
                value string conflict with a prefixed units argument.
        """
        # Remember the source's binary/decimal mode when copying an FSize
        in_convert = value._convert if isinstance(value, FSize) else None
        str_units = None
        number: Any = value
        if isinstance(value, str):
            m = _RE_STR_UNITS.search(value)
            if m is not None:
                str_units = m.group(0).strip()
                number = value[: m.start()]
        try:
            number = float(number)
        except ValueError as exc:
            raise ValueError(
                f"could not convert value to {cls.__name__}: '{value}'"
            ) from exc
        # The value must be a positive, finite number
        if not math.isfinite(number):
            raise ValueError(f"{cls.__name__} must be finite: {number}")
        if number < 0:
            raise ValueError(f"{cls.__name__} cannot be negative: {number}")
        # The units argument must always be valid, even when the value
        # string carries its own units
        arg_units = _RE_UNITS.match(units)
        if arg_units is None:
            raise ValueError(f"Unknown units: {units}")
        in_units = arg_units
        if str_units is not None:
            str_match = _RE_UNITS.match(str_units)
            if str_match is None:
                # _RE_STR_UNITS (with \Z, not $) guarantees this match
                # succeeds; this is a defensive check, not reachable in
                # practice, kept explicit instead of `assert` so it does
                # not depend on `python -O`.
                raise ValueError(f"Unknown units: {str_units}")
            if _canonical_units(arg_units) != "B" and _canonical_units(
                str_match
            ) != _canonical_units(arg_units):
                raise ValueError(
                    f"units mismatch: value has '{str_units}' but "
                    f"units argument is '{units}'"
                )
            in_units = str_match
        has_i = in_units[2] is not None
        no_prefix = in_units[1] is None
        convert: float = 1024 if (has_i or no_prefix) else 1000
        if no_prefix and in_convert is not None:
            # Copying an FSize with unprefixed units keeps its mode
            convert = in_convert
        if in_units[1] is not None:
            prefix = in_units[1].upper()
            number *= convert ** _UNIT_POWERS[prefix]
        instance = super().__new__(cls, number)
        instance._convert = convert
        return instance

    def __str__(self) -> str:
        """Return the string representation of the FSize value.

        Returns:
            str: The string representation of the FSize value.
        """
        return f"{self.real}"

    def __repr__(self) -> str:
        """Return an unambiguous representation of the FSize value.

        Returns:
            str: A representation that identifies the type and value.
        """
        return f"FSize({self.real})"

    def __format__(self, format_spec: str) -> str:
        """Format the FSize value.

        Format the FSize value according to the given format specifier. The
        format specifier can include most of the same options as the built-in
        float type, but with the following differences:

        - FSize uses the SI (International System of Units) prefixes for binary
          prefixes (KiB, MiB, GiB, TiB, PiB, EiB) or decimal prefixes (KB, MB,
          GB, TB, PB, EB).  You cannot use the float format specifiers for
          binary prefixes (e.g. "f", "g", or "n").  The size will be converted
          to the chosen units.
        - FSize only accepts the width specifier.  The precision specifier is
          chosen from the output value and the width specified.
        - FSize does not support the "+" or "-" sign specifiers.
        - FSize will attempt to not display the number in scientific notation.
          The exception to this is for very small numbers with a negative
          exponent.

        Arguments:
            format_spec (str): The format specifier.  The unit may be one
                of "K", "M", "G", "T", "P", "E", or "B"; a bare "B" (or
                "iB") formats the value in bytes, and when no unit is
                given the default is "K".  The precision is chosen from
                the value and the width so the number avoids scientific
                notation without showing spurious floating-point digits.
                An empty format_spec returns str(self) as per Python's
                data model.

        Returns:
            str: The formatted string.

        Raises:
            ValueError: If the format specifier is invalid.

        .. seealso::

            - `Python Format Specification Mini-Language`_

        .. _Python Format Specification Mini-Language:
           https://docs.python.org/3/library/string.html#format-specification-mini-language
        """
        if not format_spec:
            return str(self)

        # Default values for format specifiers
        fill = ""
        align = ""
        width = 0
        grouping = ""
        unit = "K"

        match = _RE_FORMAT_SPEC.match(format_spec)
        if match:
            fill = match.group("fill") or fill
            align = match.group("align") or align
            width = int(match.group("width")) if match.group("width") else width
            if width > _MAX_FORMAT_WIDTH:
                raise ValueError(
                    f"Unknown format code '{format_spec}' "
                    f"for object of type '{self.__class__.__name__}'"
                )
            grouping = match.group("grouping") or grouping
            if match.group("unit"):
                unit = match.group("unit").upper()
            elif match.group("i") or match.group("b"):
                # A bare "B", "b", or "iB" means bytes (no conversion)
                unit = "B"
        else:
            raise ValueError(
                f"Unknown format code '{format_spec}' "
                f"for object of type '{self.__class__.__name__}'"
            )

        # Convert the number to the appropriate unit
        n = self.real / self._convert ** _UNIT_POWERS[unit]

        log_digits = math.floor(math.log10(n)) + 1 if n > 0 else 0
        # Significant digits in the shortest representation of n; a width
        # beyond this only pads instead of exposing floating-point noise.
        natural_digits = max(1, len(re.sub(r"\.|e.*$", "", repr(n)).strip("0")))
        precision = max(log_digits, min(width, natural_digits), 0)
        # If rounding carries the value up to the next power of 10, widen
        # the precision so the result still avoids scientific notation.
        rounded = float(f"{n:.{precision}g}")
        if rounded > 0:
            precision = max(precision, math.floor(math.log10(rounded)) + 1)
        out_format_spec = (
            f"{fill}{align}{width}{grouping}" + "." + str(precision) + "g"
        )
        try:
            return f"{n:{out_format_spec}}"
        except Exception as exc:
            raise ValueError(
                f"Unknown format code '{format_spec}' "
                f"for object of type '{self.__class__.__name__}'"
            ) from exc

    def to_bytes(self) -> float:
        """Return the value in bytes.

        Returns:
            float: The value in bytes.
        """
        return self.real

    def to_k(self) -> float:
        """Return the value in KB or KiB.

        Returns:
            float: The value in KB or KiB.
        """
        return self.real / self._convert

    def to_m(self) -> float:
        """Return the value in MB or MiB.

        Returns:
            float: The value in MB or MiB.
        """
        return self.real / self._convert**2

    def to_g(self) -> float:
        """Return the value in GB or GiB.

        Returns:
            float: The value in GB or GiB.
        """
        return self.real / self._convert**3

    def to_t(self) -> float:
        """Return the value in TB or TiB.

        Returns:
            float: The value in TB or TiB.
        """
        return self.real / self._convert**4

    def to_p(self) -> float:
        """Return the value in PB or PiB.

        Returns:
            float: The value in PB or PiB.
        """
        return self.real / self._convert**5

    def to_e(self) -> float:
        """Return the value in EB or EiB.

        Returns:
            float: The value in EB or EiB.
        """
        return self.real / self._convert**6
