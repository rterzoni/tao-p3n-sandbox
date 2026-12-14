from leap import is_leap_year


def test_2024_is_leap_year():
    assert is_leap_year(2024) is True


def test_2023_is_not_leap_year():
    assert is_leap_year(2023) is False
