class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        row = [set() for _ in range(9)]
        col = [set() for _ in range(9)]
        box = [set() for _ in range(9)]
        for i in range(9):
            for j in range(9):
                ch = board[i][j]
                if ch == '.':
                    continue
                b = (i // 3) * 3 + j // 3
                if ch in row[i] or ch in col[j] or ch in box[b]:
                    return False
                row[i].add(ch)
                col[j].add(ch)
                box[b].add(ch)
        return True
