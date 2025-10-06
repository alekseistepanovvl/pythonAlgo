
from typing import List

import pytest
from solutions.generate_parenthesis.Solution import Solution
from collections import Counter


@pytest.mark.parametrize(
    "n, expected",
    [
      (3, ["((()))","(()())","(())()","()(())","()()()"]),
      (1, ["()"])
    ]
)
def test_generate_parenthesis(n:int, expected: List[str]):
  sol = Solution()
  assert sorted(expected) == sorted(sol.generateParenthesis(n))