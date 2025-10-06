import pytest
from solutions.zigzag_conversion.Solution import Solution

@pytest.mark.parametrize(
    "s, numRows, expected",
    [
        ("PAYPALISHIRING", 3, "PAHNAPLSIIGYIR"),
        ("PAYPALISHIRING", 4, "PINALSIGYAHRPI"),
        ("PAYPALISHIRING", 1, "PAYPALISHIRING"),
        ("PAYPALISHIRING", 2, "PYAIHRNAPLSIIG"),
        ("HOME", 4, "HOME"),
        ("HOME", 5, "HOME"),
        ("HOME", 1, "HOME"),
        ("HOME", 2, "HMOE"),
        ("HOMEC", 2, "HMCOE")
    ]
)
def test_zigzag_conversion(s: str, numRows: int, expected: str):
    sol = Solution()
    assert sol.convert(s, numRows) == expected