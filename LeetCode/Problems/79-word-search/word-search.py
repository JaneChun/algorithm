class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m = len(board[0])
        n = len(board)
        visited = set()
        first = word[0]

        def backtrack(y, x, l):
            if l == len(word) - 1:
                return True
            
            for dy, dx in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ny, nx = y + dy, x + dx
                if (
                    0 <= ny < n and 
                    0 <= nx < m and 
                    (ny, nx) not in visited and 
                    board[ny][nx] == word[l + 1]
                ):
                    visited.add((ny, nx))
                    if backtrack(ny, nx, l + 1):
                        return True
                    visited.remove((ny, nx))

        for y in range(n):
            for x in range(m):
                if board[y][x] == first:
                    visited.add((y, x))
                    if backtrack(y, x, 0): # 현재 좌표, 현재까지 맞춘 단어 수
                        return True
                    visited.remove((y, x))

        return False
            

        