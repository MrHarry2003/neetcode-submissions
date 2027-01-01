from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]: return -1
        time, rows, columns = 0, len(grid), len(grid[0])
        dq, not_fresh = deque(), set()

        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == 2:
                    dq.append((i, j, 0))
        
        moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while(dq):
            row, column, time = dq.popleft()

            for move in moves:
                tr, tc = row+move[0], column+move[1]

                if 0 <= tr < rows and 0 <= tc < columns and grid[tr][tc] == 1 and (tr, tc) not in not_fresh:
                    dq.append((tr, tc, time+1))
                    not_fresh.add((tr, tc))
        
        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == 1 and (i, j) not in not_fresh:
                    return -1
        
        return time