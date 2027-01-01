from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        if not grid or not grid[0]: return

        dq, rows, columns = deque(), len(grid), len(grid[0])
        moves = [(-1, 0), (1, 0), (0, 1), (0, -1)]
        inf = 2147483647
        
        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == 0:
                    dq.append((i, j, 0))
        
        while(dq):
            r, c, val = dq.popleft()

            for move in moves:
                tr, tc = r+move[0], c+move[1]
                
                if 0 <= tr < rows and 0 <= tc < columns and grid[tr][tc] == inf:
                        grid[tr][tc] = val+1
                        dq.append((tr, tc, val+1))