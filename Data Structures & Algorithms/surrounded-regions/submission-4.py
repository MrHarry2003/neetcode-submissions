from collections import deque

class Solution:
    # Any 'O' connected to a boundary 'O' cannot be surrounded, 
    # so mark all such cells as safe using BFS.
    # All remaining 'O' cells are surrounded by 'X' and can be captured safely.
    # Finally, restore safe cells to 'O' and convert the remaining 'O' cells to 'X'.
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]: return

        rows, columns = len(board), len(board[0])
        if rows < 3 or columns < 3: return
        boundary_dq = deque()

        def assign_as_safe(row, column):
            if board[row][column] == 'O':
                board[row][column] = 'S'
                boundary_dq.append((row, column))
        
        for row in range(rows):
            assign_as_safe(row, 0)
            assign_as_safe(row, columns-1)
        
        for column in range(columns):
            assign_as_safe(0, column)
            assign_as_safe(rows-1, column)
        
        moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        while(boundary_dq):
            r, c = boundary_dq.popleft()

            for move in moves:
                tr, tc = r+move[0], c+move[1]

                if 0 <= tr < rows and 0 <= tc < columns and board[tr][tc] == 'O':
                    board[tr][tc] = 'S'
                    boundary_dq.append((tr,tc))

        for i in range(0, rows):
            for j in range(0, columns):
                if board[i][j] == 'S': board[i][j] = 'O'
                elif board[i][j] == 'O': board[i][j] = 'X'
                    
                        