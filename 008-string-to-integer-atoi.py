class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        res = 0
        pos = 0
        fl = 1
        while pos < n and s[pos] == ' ':
            pos += 1
        if pos < n and s[pos] == '-':
            fl = -1
            pos = pos + 1
        elif pos < n and s[pos] == '+':
            pos = pos + 1
        elif pos < n and (s[pos] < '0' or s[pos] > '9'):
            return 0
        while pos < n and (s[pos] >= '0' and s[pos] <= '9'):
            res = res * 10 + ord(s[pos]) - ord('0')
            pos = pos + 1
        res *= fl
        if res >= (1 << 31):
            res = (1 << 31) - 1
        elif res < -(1 << 31):
            res = -(1 << 31)
        return res
