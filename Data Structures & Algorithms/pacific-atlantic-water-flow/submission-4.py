from collections import deque
from typing import List

class Solution:
    # Instead of thinking that which cells could reach pacific and atlantic
    # Think which all cells could the pacific and atlantic reach.
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []

        rows, cols = len(heights), len(heights[0])
        moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def bfs(starts):
            visited = set(starts)
            dq = deque(starts)

            while dq:
                r, c = dq.popleft()

                for dr, dc in moves:
                    nr, nc = r + dr, c + dc

                    if (
                        0 <= nr < rows
                        and 0 <= nc < cols
                        and (nr, nc) not in visited
                        and heights[nr][nc] >= heights[r][c]
                    ):
                        visited.add((nr, nc))
                        dq.append((nr, nc))
                        
            # Return all reachable cells.
            return visited

        pacific = (
            [(0, c) for c in range(cols)] +
            [(r, 0) for r in range(rows)]
        )

        atlantic = (
            [(rows - 1, c) for c in range(cols)] +
            [(r, cols - 1) for r in range(rows)]
        )

        pacific_reachable = bfs(pacific)
        atlantic_reachable = bfs(atlantic)

        # The & operator performs set intersection.
        return [
            [r, c]
            for r, c in pacific_reachable & atlantic_reachable
        ]