class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        def dfs(r,c,pos):
            if pos == len(word):
                return True
            if (r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[pos]):
                return False
            curr = board[r][c]
            board[r][c] = '#'
            pos += 1
            res = dfs(r+1,c,pos) or dfs(r,c+1,pos) or dfs(r-1,c,pos) or dfs(r,c-1,pos)
            board[r][c] = curr
            return res


        for r in range(rows):
            for c in range(cols):
                if dfs(r,c,0):
                    return True
        return False

