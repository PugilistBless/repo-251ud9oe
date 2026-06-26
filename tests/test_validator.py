"""Comprehensive tests for the validator module."""

from src.validator import (
    is_in_range,
    is_non_empty_string,
    is_positive_number,
    is_valid_email,
    is_valid_ip,
    is_valid_phone,
    is_valid_url,
    validate_password,
)


class TestIsValidEmail:
    def test_valid(self):
        assert is_valid_email("user@example.com") is True

    def test_valid_with_dots(self):
        assert is_valid_email("first.last@example.co.uk") is True

    def test_valid_with_plus(self):
        assert is_valid_email("user+tag@example.com") is True

    def test_invalid_no_at(self):
        assert is_valid_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert is_valid_email("user@") is False

    def test_non_string(self):
        assert is_valid_email(123) is False

    def test_empty_string(self):
        assert is_valid_email("") is False


class TestIsValidPhone:
    def test_valid_10_digits(self):
        assert is_valid_phone("1234567890") is True

    def test_valid_with_dashes(self):
        assert is_valid_phone("123-456-7890") is True

    def test_valid_with_parens(self):
        assert is_valid_phone("(123) 456-7890") is True

    def test_valid_with_country_code(self):
        assert is_valid_phone("+11234567890") is True

    def test_invalid_too_short(self):
        assert is_valid_phone("123") is False

    def test_non_string(self):
        assert is_valid_phone(1234567890) is False


class TestIsValidUrl:
    def test_valid_http(self):
        assert is_valid_url("http://example.com") is True

    def test_valid_https(self):
        assert is_valid_url("https://example.com") is True

    def test_valid_with_path(self):
        assert is_valid_url("https://example.com/path/to/page") is True

    def test_invalid_no_protocol(self):
        assert is_valid_url("example.com") is False

    def test_invalid_ftp(self):
        assert is_valid_url("ftp://example.com") is False

    def test_non_string(self):
        assert is_valid_url(123) is False

    def test_empty_string(self):
        assert is_valid_url("") is False


class TestIsValidIp:
    def test_valid(self):
        assert is_valid_ip("192.168.1.1") is True

    def test_valid_zeros(self):
        assert is_valid_ip("0.0.0.0") is True

    def test_valid_max(self):
        assert is_valid_ip("255.255.255.255") is True

    def test_invalid_too_high(self):
        assert is_valid_ip("256.1.1.1") is False

    def test_invalid_negative(self):
        assert is_valid_ip("-1.0.0.0") is False

    def test_invalid_too_few_octets(self):
        assert is_valid_ip("192.168.1") is False

    def test_invalid_too_many_octets(self):
        assert is_valid_ip("192.168.1.1.1") is False

    def test_invalid_leading_zeros(self):
        assert is_valid_ip("192.168.01.1") is False

    def test_non_string(self):
        assert is_valid_ip(192) is False

    def test_invalid_letters(self):
        assert is_valid_ip("abc.def.ghi.jkl") is False


class TestIsNonEmptyString:
    def test_valid(self):
        assert is_non_empty_string("hello") is True

    def test_whitespace_only(self):
        assert is_non_empty_string("   ") is False

    def test_empty(self):
        assert is_non_empty_string("") is False

    def test_non_string(self):
        assert is_non_empty_string(123) is False

    def test_none(self):
        assert is_non_empty_string(None) is False


class TestIsPositiveNumber:
    def test_positive_int(self):
        assert is_positive_number(5) is True

    def test_positive_float(self):
        assert is_positive_number(3.14) is True

    def test_zero(self):
        assert is_positive_number(0) is False

    def test_negative(self):
        assert is_positive_number(-1) is False

    def test_boolean(self):
        assert is_positive_number(True) is False

    def test_string(self):
        assert is_positive_number("5") is False


class TestIsInRange:
    def test_in_range(self):
        assert is_in_range(5, 1, 10) is True

    def test_at_min(self):
        assert is_in_range(1, 1, 10) is True

    def test_at_max(self):
        assert is_in_range(10, 1, 10) is True

    def test_below_range(self):
        assert is_in_range(0, 1, 10) is False

    def test_above_range(self):
        assert is_in_range(11, 1, 10) is False

    def test_non_number(self):
        assert is_in_range("5", 1, 10) is False

    def test_boolean(self):
        assert is_in_range(True, 0, 2) is False


class TestValidatePassword:
    def test_strong_password(self):
        result = validate_password("Str0ng!Pass")
        assert result["is_valid"] is True
        assert result["has_minimum_length"] is True
        assert result["has_uppercase"] is True
        assert result["has_lowercase"] is True
        assert result["has_digit"] is True
        assert result["has_special_char"] is True

    def test_too_short(self):
        result = validate_password("Ab1!")
        assert result["has_minimum_length"] is False
        assert result["is_valid"] is False

    def test_no_uppercase(self):
        result = validate_password("lowercase1!")
        assert result["has_uppercase"] is False
        assert result["is_valid"] is False

    def test_no_lowercase(self):
        result = validate_password("UPPERCASE1!")
        assert result["has_lowercase"] is False
        assert result["is_valid"] is False

    def test_no_digit(self):
        result = validate_password("NoDigits!!")
        assert result["has_digit"] is False
        assert result["is_valid"] is False

    def test_no_special(self):
        result = validate_password("NoSpecial1")
        assert result["has_special_char"] is False
        assert result["is_valid"] is False

    def test_non_string(self):
        result = validate_password(12345678)
        assert result["is_valid"] is False
