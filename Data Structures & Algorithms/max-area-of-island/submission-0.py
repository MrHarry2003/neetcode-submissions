from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]: return 0

        max_area = 0
        dq, visited = deque(), set()
        rows, columns = len(grid), len(grid[0])
        moves = [(1, 0), (-1 , 0), (0, 1), (0, -1)]

        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == 1 and (i, j) not in visited:
                    dq.append((i, j))
                    visited.add((i, j))
                    area = 0

                    while(dq):
                        area += 1
                        idx = dq.popleft()

                        for move in moves:
                            tr, tc = idx[0]+move[0], idx[1]+move[1]

                            if 0 <= tr < rows and 0 <= tc < columns and (tr, tc) not in visited and grid[tr][tc] == 1:
                                dq.append((tr, tc))
                                visited.add((tr, tc))
                        
                    max_area = max(area, max_area)
        
        return max_area