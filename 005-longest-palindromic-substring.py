class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        ans = 0
        pos = 0
        res = ""
        for i in range(n):
            l = i
            r = i
            while l - 1 >= 0 and r + 1 < n and s[l - 1] == s[r + 1]:
                l -= 1
                r += 1
            if r - l + 1 > ans:
                ans = r - l + 1
                pos = l
            l = i + 1
            r = i
            while l - 1 >= 0 and r + 1 < n and s[l - 1] == s[r + 1]:
                l -= 1
                r += 1
            if r - l + 1 > ans:
                ans = r - l + 1
                pos = l
        for i in range(ans):
            res += s[pos + i]
        return res
