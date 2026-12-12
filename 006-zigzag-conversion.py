class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        n = len(s)
        res = ""
        for i in range(numRows):
            j = i
            a = (numRows - i - 1) * 2
            b = i * 2
            fl = 0
            if i == 0:
                b = a
            if i == numRows - 1:
                a = b
            while j < n:
                res += s[j]
                if fl == 0:
                    j += a
                    fl = 1
                else:
                    j += b
                    fl = 0
        return res
