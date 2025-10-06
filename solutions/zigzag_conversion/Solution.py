#6. Zigzag Conversion
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        result_parts = []
        len = s.__len__()
        for i in range(numRows):
            if i >= len: 
                break
            cur_i: int = i
            while cur_i < len:
                result_parts.append(s[cur_i])
                if i != 0 and i != numRows - 1:
                    inter_cur_i = cur_i + (numRows-i) + (numRows-i-2)
                    if (inter_cur_i < len):
                        result_parts.append(s[inter_cur_i])
                    else:
                        break
                cur_i = cur_i + numRows + (numRows-2)
        return "".join(result_parts)