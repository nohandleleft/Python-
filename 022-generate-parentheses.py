class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = list()
        def dfs(pos: int,cnt: int,now: str):
            if pos <= n * 2:
                if cnt < n:
                    dfs(pos + 1,cnt + 1,now + '(')
                if cnt * 2 > pos - 1:
                    dfs(pos + 1,cnt,now + ')')
            else:
                res.append(now)
        dfs(1,0,"")
        return res
