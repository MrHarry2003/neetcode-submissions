from collections import deque

class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]: return []

        rows, columns = len(heights), len(heights[0])
        moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        result = []

        def is_pacific_coordinate(row: int, column: int):
            return row == 0 or column == 0
        
        def is_atlantic_coordinate(row: int, column: int):
            return row == rows-1 or column == columns-1

        def check_for_water_flow(row: int, column: int):
            # Preserved state for whole execution for this function
            is_pacific = is_pacific_coordinate(row, column)
            is_atlantic = is_atlantic_coordinate(row, column) 

            if is_pacific and is_atlantic:
                result.append([row, column])
                return True

            dq, visited = deque(), set()
            dq.append((row, column))
            visited.add((row, column))

            while(dq):
                r, c = dq.popleft()

                for move in moves:
                    tr, tc = r+move[0], c+move[1]
                    tup = (tr, tc)
                    
                    if 0 <= tr < rows and 0 <= tc < columns and tup not in visited and heights[tr][tc] <= heights[r][c]:
                        is_pacific = is_pacific or is_pacific_coordinate(tr, tc)
                        is_atlantic = is_atlantic or is_atlantic_coordinate(tr, tc)

                        if is_pacific and is_atlantic:
                            result.append([row, column])
                            return True
                        
                        dq.append(tup)
                        visited.add(tup)
            
            return False
                    
        for i in range(rows):
            for j in range(columns):
                print(i,j)
                check_for_water_flow(i, j)

        return result