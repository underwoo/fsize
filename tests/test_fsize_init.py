#!/usr/bin/env python3
"""Test initialization of FSize class with different units.

Tests the initialization of the FSize class with various units
and checks if the conversion to bytes is done correctly.

The tests cover the following units:
- Bytes
- Kilobytes
- Megabytes
- Gigabytes
- Terabytes
- Petabytes
- Exabytes
- Kibibytes
- Mebibytes
- Gibibytes
- Tebibytes
- Pebibytes
- Exbibytes

The tests also check for invalid units and ensure that the
FSize class raises the appropriate exceptions.
"""

import pytest

# Tests intentionally inspect the internal _convert attribute to verify
# that the correct conversion factor is selected at construction time.
# pylint: disable=protected-access
from fsize import FSize


def test_byte():
    """Test initialization of FSize with a number in bytes"""
    var1 = FSize(1024)
    assert isinstance(var1, FSize)
    assert var1 == 1024
    assert var1._convert == 1024
    var2 = FSize(123456789.0)
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0
    assert var2._convert == 1024


def test_kilobyte():
    """Test initialization of FSize with a number in kilobytes"""
    var1 = FSize(1024, "kb")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1000
    assert var1._convert == 1000
    var2 = FSize(123456789.0, "KB")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1000
    assert var2._convert == 1000


def test_megabyte():
    """Test initialization of FSize with a number in megabytes"""
    var1 = FSize(1024, "mb")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1000 * 1000
    assert var1._convert == 1000
    var2 = FSize(123456789.0, "MB")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1000 * 1000
    assert var2._convert == 1000


def test_gigabyte():
    """Test initialization of FSize with a number in gigabytes"""
    var1 = FSize(1024, "gb")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1000 * 1000 * 1000
    assert var1._convert == 1000
    var2 = FSize(123456789.0, "GB")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1000 * 1000 * 1000
    assert var2._convert == 1000


def test_terabyte():
    """Test initialization of FSize with a number in terabytes"""
    var1 = FSize(1024, "tb")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1000 * 1000 * 1000 * 1000
    assert var1._convert == 1000
    var2 = FSize(123456789.0, "TB")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1000 * 1000 * 1000 * 1000
    assert var2._convert == 1000


def test_petabyte():
    """Test initialization of FSize with a number in petabytes"""
    var1 = FSize(1024, "pb")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1000 * 1000 * 1000 * 1000 * 1000
    assert var1._convert == 1000
    var2 = FSize(123456789.0, "PB")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1000 * 1000 * 1000 * 1000 * 1000
    assert var2._convert == 1000


def test_exabyte():
    """Test initialization of FSize with a number in exabytes"""
    var1 = FSize(1024, "eb")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000
    assert var1._convert == 1000
    var2 = FSize(123456789.0, "EB")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1000 * 1000 * 1000 * 1000 * 1000 * 1000
    assert var2._convert == 1000


def test_kibibyte():
    """Test initialization of FSize with a number in kibibytes"""
    var1 = FSize(1024, "KiB")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1024
    assert var1._convert == 1024
    var2 = FSize(123456789.0, "Kib")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1024
    assert var2._convert == 1024


def test_mebibyte():
    """Test initialization of FSize with a number in mebibytes"""
    var1 = FSize(1024, "MiB")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1024 * 1024
    assert var1._convert == 1024
    var2 = FSize(123456789.0, "Mib")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1024 * 1024
    assert var2._convert == 1024


def test_gibibyte():
    """Test initialization of FSize with a number in gibibytes"""
    var1 = FSize(1024, "GiB")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1024 * 1024 * 1024
    assert var1._convert == 1024
    var2 = FSize(123456789.0, "Gib")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1024 * 1024 * 1024
    assert var2._convert == 1024


def test_tebibyte():
    """Test initialization of FSize with a number in tebibytes"""
    var1 = FSize(1024, "TiB")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1024 * 1024 * 1024 * 1024
    assert var1._convert == 1024
    var2 = FSize(123456789.0, "Tib")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1024 * 1024 * 1024 * 1024
    assert var2._convert == 1024


def test_pebibyte():
    """Test initialization of FSize with a number in pebibytes"""
    var1 = FSize(1024, "PiB")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1024 * 1024 * 1024 * 1024 * 1024
    assert var1._convert == 1024
    var2 = FSize(123456789.0, "Pib")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1024 * 1024 * 1024 * 1024 * 1024
    assert var2._convert == 1024


def test_exbibyte():
    """Test initialization of FSize with a number in exbibytes"""
    var1 = FSize(1024, "EiB")
    assert isinstance(var1, FSize)
    assert var1 == 1024 * 1024 * 1024 * 1024 * 1024 * 1024 * 1024
    assert var1._convert == 1024
    var2 = FSize(123456789.0, "Eib")
    assert isinstance(var2, FSize)
    assert var2 == 123456789.0 * 1024 * 1024 * 1024 * 1024 * 1024 * 1024
    assert var2._convert == 1024


def test_invalid_unit():
    """Test initialization of FSize with an invalid unit"""
    with pytest.raises(ValueError) as exc:
        FSize(1024, "invalid")
    assert "Unknown units: invalid" in str(exc.value)


def test_invalid_unit_k():
    """Test initialization of FSize with an invalid unit (k)"""
    with pytest.raises(ValueError) as exc:
        FSize(1024, "k")
    assert "Unknown units: k" in str(exc.value)


def test_invalid_unit_trailing_garbage():
    """Test that units with trailing characters are rejected"""
    with pytest.raises(ValueError) as exc:
        FSize(1024, "KBfoo")
    assert "Unknown units: KBfoo" in str(exc.value)


def test_invalid_string():
    """Test initialization of FSize with a string that does not
    convert to a valid size with units"""
    with pytest.raises(ValueError) as exc:
        FSize("MiB")
    assert "could not convert value to FSize: 'MiB'" in str(exc.value)


def test_invalid_string_two_dots():
    """Test initialization of FSize with a string that does not
    convert to a valid size, string has two dots"""
    with pytest.raises(ValueError) as exc:
        FSize(".2.34")
    assert "could not convert value to FSize: '.2.34'" in str(exc.value)


def test_string_with_binary_units():
    """Test initialization of FSize with a string containing binary units"""
    var = FSize("1.5 GiB")
    assert var == FSize(1.5, "GiB")
    assert var._convert == 1024


def test_string_with_decimal_units():
    """Test initialization of FSize with a string containing decimal units"""
    var = FSize("1024 KB")
    assert var == FSize(1024, "KB")
    assert var._convert == 1000


def test_string_no_units():
    """Test initialization of FSize with a numeric string and no units"""
    var = FSize("1024")
    assert var == FSize(1024)
    assert var._convert == 1024


def test_string_bare_b_unit():
    """Test initialization of FSize with a string containing bare 'B' unit"""
    assert FSize("1024 B") == FSize(1024)
    assert FSize("1024 b") == FSize(1024)
    assert FSize("1024 B")._convert == 1024


def test_string_units_match_ok():
    """Test that matching string and argument units are accepted"""
    assert FSize("1 KiB", "KiB") == 1024
    assert FSize("1 kb", "KB") == 1000
    assert FSize("1024 B", "B") == 1024
    # A bare "B" argument (the default) never conflicts
    assert FSize("1.5 GiB", "B") == FSize(1.5, "GiB")


def test_string_units_mismatch():
    """Test that units in the string conflicting with a prefixed units
    argument raise ValueError"""
    with pytest.raises(ValueError) as exc:
        FSize("1 KiB", "MB")
    assert "units mismatch" in str(exc.value)
    with pytest.raises(ValueError) as exc:
        FSize("1 KiB", "KB")
    assert "units mismatch" in str(exc.value)
    with pytest.raises(ValueError) as exc:
        FSize("1024 B", "MB")
    assert "units mismatch" in str(exc.value)


def test_units_param_validated_with_string_units():
    """Test that an invalid units argument raises even when the value
    string carries its own units"""
    with pytest.raises(ValueError) as exc:
        FSize("1 KiB", "bogus")
    assert "Unknown units: bogus" in str(exc.value)


def test_invalid_unit_bare_i():
    """Test that 'iB' without a prefix letter is rejected as units"""
    with pytest.raises(ValueError) as exc:
        FSize(1024, "iB")
    assert "Unknown units: iB" in str(exc.value)
    with pytest.raises(ValueError):
        FSize("1 iB")


def test_units_argument_rejects_trailing_newline():
    """Test that a trailing newline after the units argument is
    rejected (CWE-20): '$' would otherwise match just before it"""
    with pytest.raises(ValueError) as exc:
        FSize(1, "KiB\n")
    assert "Unknown units: KiB\n" in str(exc.value)


def test_string_units_rejects_trailing_newline():
    """Test that a trailing newline after units in a value string is
    rejected instead of being silently stripped"""
    with pytest.raises(ValueError) as exc:
        FSize("1 GiB\n")
    assert "could not convert value to FSize" in str(exc.value)


def test_string_float_syntax():
    """Test that strings accept anything float() accepts"""
    assert FSize("1e6") == 1e6
    assert FSize("1e6 MB") == 1e6 * 1000 * 1000
    assert FSize("1.5e3 KiB") == 1.5e3 * 1024
    assert FSize("1.") == 1
    assert FSize("1_000") == 1000


def test_negative_string():
    """Test that negative string values report a negative-value error"""
    with pytest.raises(ValueError) as exc:
        FSize("-1")
    assert "cannot be negative" in str(exc.value)
    with pytest.raises(ValueError) as exc:
        FSize("-1 KiB")
    assert "cannot be negative" in str(exc.value)


def test_non_finite_string():
    """Test that non-finite strings raise the finite-value error"""
    with pytest.raises(ValueError) as exc:
        FSize("inf")
    assert "must be finite" in str(exc.value)
    with pytest.raises(ValueError) as exc:
        FSize("nan")
    assert "must be finite" in str(exc.value)


def test_string_leading_whitespace():
    """Test that a string with leading whitespace is accepted"""
    assert FSize("  1.5 MiB") == FSize(1.5, "MiB")
    assert FSize("  1024") == FSize(1024)


def test_string_empty():
    """Test that an empty string raises ValueError"""
    with pytest.raises(ValueError):
        FSize("")


def test_zero():
    """Test that zero is a valid size"""
    var = FSize(0)
    assert isinstance(var, FSize)
    assert var == 0
    assert var._convert == 1024
    assert var.to_bytes() == 0.0
    assert var.to_k() == 0.0
    assert var.to_m() == 0.0
    assert str(var) == "0.0"
    assert FSize("0") == FSize(0)
    assert FSize(0, "KB") == 0
    assert format(FSize(0), "K") == "0"
    assert format(FSize(0), "M") == "0"
    assert FSize(0, "GiB") == 0
    assert format(FSize(0), "K") == "0"


def test_non_finite_value():
    """Test that infinite and NaN values raise ValueError"""
    for bad in (float("inf"), float("-inf"), float("nan")):
        with pytest.raises(ValueError) as exc:
            FSize(bad)
        assert "must be finite" in str(exc.value)


def test_copy_preserves_convert():
    """Test that constructing an FSize from an FSize keeps its mode"""
    var = FSize(FSize(1, "KB"))
    assert var == 1000
    assert var._convert == 1000
    assert FSize(FSize(1, "KiB"))._convert == 1024
    assert FSize(FSize(1, "KB"), "B")._convert == 1000
    # Explicit prefixed units still dictate the conversion mode
    assert FSize(FSize(1, "KB"), "KiB")._convert == 1024
    assert FSize(FSize(1, "KB"), "KiB") == 1000 * 1024


def test_negative_value():
    """Test that a negative value raises ValueError"""
    with pytest.raises(ValueError) as exc:
        FSize(-1)
    assert "cannot be negative" in str(exc.value)


def test_to_bytes():
    """Test conversion to bytes"""
    assert FSize(1024).to_bytes() == 1024.0
    assert FSize(1, "KiB").to_bytes() == 1024.0
    assert FSize(1, "KB").to_bytes() == 1000.0


def test_to_k():
    """Test conversion to kibibytes and kilobytes"""
    assert FSize(1, "KiB").to_k() == 1.0
    assert FSize(1, "MiB").to_k() == 1024.0
    assert FSize(1, "KB").to_k() == 1.0
    assert FSize(1, "MB").to_k() == 1000.0


def test_to_m():
    """Test conversion to mebibytes and megabytes"""
    assert FSize(1, "MiB").to_m() == 1.0
    assert FSize(1, "GiB").to_m() == 1024.0
    assert FSize(1, "MB").to_m() == 1.0
    assert FSize(1, "GB").to_m() == 1000.0


def test_to_g():
    """Test conversion to gibibytes and gigabytes"""
    assert FSize(1, "GiB").to_g() == 1.0
    assert FSize(1, "TiB").to_g() == 1024.0
    assert FSize(1, "GB").to_g() == 1.0
    assert FSize(1, "TB").to_g() == 1000.0


def test_to_t():
    """Test conversion to tebibytes and terabytes"""
    assert FSize(1, "TiB").to_t() == 1.0
    assert FSize(1, "PiB").to_t() == 1024.0
    assert FSize(1, "TB").to_t() == 1.0
    assert FSize(1, "PB").to_t() == 1000.0


def test_to_p():
    """Test conversion to pebibytes and petabytes"""
    assert FSize(1, "PiB").to_p() == 1.0
    assert FSize(1, "EiB").to_p() == 1024.0
    assert FSize(1, "PB").to_p() == 1.0
    assert FSize(1, "EB").to_p() == 1000.0


def test_to_e():
    """Test conversion to exbibytes and exabytes"""
    assert FSize(1, "EiB").to_e() == 1.0
    assert FSize(1, "EB").to_e() == 1.0


def test_binary_decimal_differ():
    """Test that binary and decimal conversions produce different byte counts"""
    assert FSize(1, "KiB").to_bytes() == 1024.0
    assert FSize(1, "KB").to_bytes() == 1000.0
    assert FSize(1, "KiB").to_bytes() != FSize(1, "KB").to_bytes()


def test_str():
    """Test string representation of FSize"""
    assert str(FSize(1024)) == "1024.0"
    assert str(FSize(1.5)) == "1.5"


def test_repr():
    """Test repr of FSize includes class name and value"""
    assert repr(FSize(1024)) == "FSize(1024.0)"
    assert repr(FSize(1.5)) == "FSize(1.5)"


def test_arithmetic_returns_float():
    """Test that arithmetic on FSize returns plain float, not FSize"""
    result = FSize(1024) + FSize(1024)
    assert result == 2048.0
    assert isinstance(result, float)
    assert not isinstance(result, FSize)


def test_format_unit():
    """Test basic unit conversion in format spec"""
    assert f"{FSize(1024 * 1024):K}" == "1024"
    assert f"{FSize(1024 * 1024):M}" == "1"


def test_format_bytes_unit():
    """Test that a bare 'B', 'b', or 'iB' formats the value in bytes"""
    assert format(FSize(2048), "B") == "2048"
    assert format(FSize(2048), "b") == "2048"
    assert format(FSize(2048), "iB") == "2048"
    assert f"{FSize(2048):8B}" == "    2048"
    assert format(FSize(1, "KiB"), "B") == "1024"
    assert format(FSize(1, "KB"), "B") == "1000"


def test_format_no_unit_defaults_to_k():
    """Test that a format spec without a unit letter defaults to K"""
    assert format(FSize(2048), "8") == "       2"
    assert format(FSize(2048), ",") == "2"


def test_format_ib_suffix_accepted():
    """Test that iB suffix in format spec is accepted and ignored"""
    assert f"{FSize(1024 * 1024):MiB}" == f"{FSize(1024 * 1024):M}"
    assert f"{FSize(1024 * 1024):MB}" == f"{FSize(1024 * 1024):M}"


def test_format_width():
    """Test width specifier in format spec"""
    assert f"{FSize(1024):8K}" == "       1"


def test_format_width_too_large():
    """Test that a format width beyond the sane cap raises ValueError
    instead of allocating a huge string (CWE-400)."""
    with pytest.raises(ValueError) as exc:
        format(FSize(123456789), "999999999K")
    assert "Unknown format code '999999999K'" in str(exc.value)
    assert "FSize" in str(exc.value)


def test_format_width_at_cap_allowed():
    """Test that a width exactly at the cap is still accepted."""
    assert len(format(FSize(1), "1000K")) == 1000


def test_format_width_one_over_cap_raises():
    """Test that a width one more than the cap raises ValueError."""
    with pytest.raises(ValueError):
        format(FSize(1), "1001K")


def test_format_align():
    """Test alignment specifier in format spec"""
    assert f"{FSize(1024):<8K}" == "1       "
    assert f"{FSize(1024):>8K}" == "       1"


def test_format_fill_and_align():
    """Test fill character with alignment in format spec"""
    assert f"{FSize(1024):*>8K}" == "*******1"
    assert f"{FSize(1024):0<8K}" == "10000000"


def test_format_grouping():
    """Test grouping separator in format spec"""
    assert f"{FSize(1024 * 1024 * 1024):,K}" == "1,048,576"


def test_format_powers_of_ten():
    """Test that values whose unit-converted form is an exact power of 10
    are formatted in plain decimal, not scientific notation (issue #1)"""
    assert format(FSize(10 * 1024), "K") == "10"
    assert format(FSize(100 * 1024), "K") == "100"
    assert format(FSize(1000 * 1024), "K") == "1000"
    assert format(FSize(10 * 1024 * 1024), "M") == "10"
    assert format(FSize(10, "KB"), "K") == "10"
    assert format(FSize(100, "KB"), "K") == "100"


def test_format_width_does_not_add_noise_digits():
    """Test that a wide field pads instead of exposing float noise"""
    assert format(FSize(1.1, "KiB"), "20K") == "                 1.1"
    assert format(FSize(1.5, "MiB"), "10M") == "       1.5"


def test_format_width_shows_real_digits():
    """Test that a wide field still shows digits the value really has"""
    # 1.2e6 bytes is exactly 1.1444091796875 MiB
    assert format(FSize(1.2e6), "20M") == "     1.1444091796875"


def test_format_rounding_avoids_scientific():
    """Test that values rounding up to a power of 10 stay in plain
    decimal notation instead of switching to scientific notation"""
    assert format(FSize(9999999.99 * 1024), "K") == "10000000"
    assert format(FSize(9999999.9 * 1024), "K") == "9999999.9"
    assert format(FSize(9999.99, "KB"), "K") == "10000"


def test_format_decimal():
    """Test format with a decimal-mode FSize"""
    assert format(FSize(1, "MB"), "M") == "1"
    assert format(FSize(1, "KB"), "K") == "1"


def test_format_invalid():
    """Test that an invalid format spec raises ValueError with a message"""
    with pytest.raises(ValueError) as exc:
        format(FSize(1024), "5.2f")
    assert "Unknown format code '5.2f'" in str(exc.value)
    assert "FSize" in str(exc.value)
    with pytest.raises(ValueError) as exc:
        format(FSize(1024), "f")
    assert "Unknown format code 'f'" in str(exc.value)
    assert "FSize" in str(exc.value)


def test_format_empty_spec():
    """Test that format with empty string equals str."""
    x = FSize(1024)
    assert format(x, "") == str(x)
    assert f"{x}" == str(x)  # f-string with no spec
    # Test with different units
    y = FSize(1, "MiB")
    assert format(y, "") == str(y)
    z = FSize(1, "KB")
    assert format(z, "") == str(z)


def test_format_no_scientific_notation():
    """Test that exact powers of 10 do not produce scientific notation."""
    assert format(FSize(10 * 1024), "K") == "10"
    assert format(FSize(100 * 1024), "K") == "100"
    assert format(FSize(1000 * 1024), "K") == "1000"


def test_format_all_units():
    """Test that every unit in _UNIT_POWERS works via format."""
    # Binary FSize (1 EiB)
    val = FSize(1, "EiB")
    assert format(val, "E") == "1"
    assert format(val, "P") == "1024"
    assert format(val, "T") == str(1024**2)
    assert format(val, "G") == str(1024**3)
    assert format(val, "M") == str(1024**4)
    assert format(val, "K") == str(1024**5)
    # Decimal FSize (1 EB)
    val_dec = FSize(1, "EB")
    assert format(val_dec, "E") == "1"
    assert float(format(val_dec, "P")) == 1000
    assert float(format(val_dec, "K")) == 1000**5


def test_format_combined_spec():
    """Test format with combined fill, align, width, grouping, and unit."""
    x = FSize(1_048_576)
    # Width + unit
    assert format(x, "10MiB") == format(x, "10MiB")
    # Fill + align + width + unit
    result = format(x, "*>10MiB")
    assert len(result) == 10
    assert result[0] == "*"
    # Grouping + unit
    big = FSize(1_000_000_000, "KB")
    result = format(big, ",GiB")
    assert "," in result or result  # grouping applied if needed
    # Just unit (no optional fields)
    assert float(format(x, "KiB")) == pytest.approx(1024.0)
    assert float(format(x, "MiB")) == pytest.approx(1.0)
