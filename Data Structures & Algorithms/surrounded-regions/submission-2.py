class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]: return

        rows, columns = len(board), len(board[0])
        if rows < 3 or columns < 3: return
        moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def traverse_for_edge(r: int, c: int, changed=[]):
            is_any_edge = False
            board[r][c] = 'X'
            changed.append((r, c))

            for move in moves:
                tr, tc = r+move[0], c+move[1]

                if 0 <= tr < rows and 0 <= tc < columns and board[tr][tc] == 'O':
                    if tr == 0 or tr == rows-1 or tc == 0 or tc == columns-1:
                        return True
                    
                    is_any_edge = is_any_edge or traverse_for_edge(tr, tc, changed)
                    if is_any_edge: return True
            
            return is_any_edge
        
        # Don't traverse the edge
        for i in range(1, rows-1):
            for j in range(1, columns-1):
                if board[i][j] == 'O':

                    changed = []
                    if traverse_for_edge(i, j, changed):
                        for change in changed:
                            board[change[0]][change[1]] = 'O'
                    
                        