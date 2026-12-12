class Solution:
    def reverse(self, x: int) -> int:
        res = 0
        fl = 1
        if (x < 0):
            fl = -1
            x = -x
        while x != 0:
            res = res * 10 + x % 10
            x //= 10
        res *= fl
        if res >= (1 << 31) or res < -(1 << 31):
            res = 0
        return res
