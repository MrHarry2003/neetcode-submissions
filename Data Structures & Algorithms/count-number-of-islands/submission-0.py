from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]: return 0

        no_of_islands = 0
        rows, columns = len(grid), len(grid[0])
        # Store visited index of matrix as tuples=(i, j)
        dq, visited_indices = deque(), set() 
        moves = [(1,0), (-1, 0), (0, 1), (0, -1)]

        for i in range(rows):
            for j in range(columns):
                if grid[i][j] == '1' and (i, j) not in visited_indices:
                    no_of_islands += 1
                    dq.append((i, j))

                    while(dq):
                        idx = dq.popleft()
                        visited_indices.add(idx)

                        for move in moves:
                            tr, tc = idx[0]+move[0], idx[1]+move[1]

                            if 0 <= tr < rows and 0 <= tc < columns and grid[tr][tc] == '1' and (tr, tc) not in visited_indices:
                                dq.append((tr, tc))
                                visited_indices.add((tr, tc))

        return no_of_islands