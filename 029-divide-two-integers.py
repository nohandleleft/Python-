class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        mx = 2**31 - 1
        mn = -2**31
        if dividend == mn and divisor == -1:
            return mx
        fl = 1
        if (dividend < 0) != (divisor < 0):
            fl = -1
        a = abs(dividend)
        b = abs(divisor)
        res = 0
        for i in range(31, -1, -1):
            if a >= (b << i):
                a -= b << i
                res += 1 << i
        if fl == -1:
            res = -res
        if res > 0:
            return min(res,mx)
        else:
            return max(res,mn)
