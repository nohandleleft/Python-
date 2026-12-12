class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        n = len(digits)
        res = list()
        a = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
        def dfs(pos: int,now: str):
            if pos == n:
                res.append(now)
            else:
                for i in a[digits[pos]]:
                    dfs(pos + 1,now + i)
        dfs(0,"")
        return res
