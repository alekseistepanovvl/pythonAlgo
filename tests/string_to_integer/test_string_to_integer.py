import pytest

from solutions.string_to_integer.Solution import Solution

@pytest.mark.parametrize(
    "s, expected",
    [
        ("42", 42),
        ("   -042", -42),
        ("1337c0d3", 1337),
        ("0-1", 0),
        ("words and 987", 0),
        ("0024", 24),
        ("00-24", 0),
        ("2147483647", 2_147_483_647),
        ("21474836474", 2_147_483_647),
        ("21474836474", 2_147_483_647),
        ("-2147483648", -2_147_483_648),
        ("-21474836484", -2_147_483_648),
        ("", 0),
        
    ]
)
def test_string_to_integer(s: str, expected: int):
    sol = Solution()
    assert sol.myAtoi(s) == expected
