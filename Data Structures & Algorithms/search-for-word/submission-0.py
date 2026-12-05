class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        r = len(board)
        c = len(board[0])

        def dfs(i, j, s):
            if i < 0 or j < 0 or i >= r or j >= c or not s or s[0] != board[i][j]:    
                return False
            if len(s) == 1:
                return True
            t = board[i][j]
            board[i][j] = "#"
            if not (dfs(i+1, j, s[1:]) or dfs(i-1, j, s[1:]) or dfs(i, j+1, s[1:]) or dfs(i, j-1, s[1:])):
                board[i][j] = t
                return False
            else:
                return True

        for i in range(r):
            for j in range(c):
                if board[i][j] == word[0]:
                    if dfs(i, j, word):
                        return True
        return False