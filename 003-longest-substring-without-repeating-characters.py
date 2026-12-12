class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        lst = 0
        ans = 0
        pos = set()
        for i in range(n):
            while s[i] in pos:
                pos.remove(s[lst])
                lst = lst + 1
            pos.add(s[i])
            ans = max(ans,i - lst + 1)
        return ans
