class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for i in range(81):
            r = i // 9
            c = i % 9
            b = 3*(r // 3) + (c // 3)
            n = board[r][c]
            if n == ".":
                continue
            if n in rows[r]:
                return False
            rows[r].add(n) 
            if n in cols[c]:
                return False
            cols[c].add(n)
            if n in boxes[b]:
                return False
            boxes[b].add(n)
        return True
            