#8. String to Integer (atoi)
class Solution:
    INT_MAX: int = 2**31-1
    INT_MIN: int = -2**31
    def myAtoi(self, s: str) -> int:
        is_pos: bool = True
        trailing_spaces: bool = True
        res: int = 0

        for cur_char in s:
            if cur_char == ' ':
                if trailing_spaces:
                    continue
                else:
                    return res
            if cur_char == '+' or cur_char == '-':
                if trailing_spaces:
                    if cur_char == '-':
                        is_pos = False
                    trailing_spaces = False
                    continue
                else:
                    return res
            if trailing_spaces:
                trailing_spaces = False
            if cur_char.isdigit():
                if is_pos:
                    if res == self.INT_MAX:
                        continue
                    res = res * 10 + int(cur_char)
                    if res > self.INT_MAX:
                        res = self.INT_MAX
                else:
                    if res == self.INT_MIN:
                        continue
                    res = res * 10 - int(cur_char)
                    if res < self.INT_MIN:
                        res = self.INT_MIN
            else:
                return res
        return res