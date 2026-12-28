class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        layouts = []

        # Set of tuples containing indexes that cannot be used
        columns_seen, diagonals_seen = set(), defaultdict(int)
        diagonal_moves = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

        def mark_availability(row: int, col: int, is_remove: bool):
            def mark_column(tup: tuple[int,int]):
                if is_remove: columns_seen.remove(tup)
                else: columns_seen.add(tup)
            
            def mark_diagonal(tup: tuple[int,int]):
                if is_remove: diagonals_seen[tup] -= 1
                else: diagonals_seen[tup] += 1

            prev_diagonals = [[row, col], [row, col], [row, col], [row, col]]
            for i in range(n):
                mark_column((i, col))

                for pos, moves in enumerate(diagonal_moves):
                    diagonal_pos = prev_diagonals[pos]
                    tr, tc = diagonal_pos[0]+moves[0], diagonal_pos[1]+moves[1]

                    if 0 <= tr < n and 0 <= tc < n:
                        mark_diagonal((tr, tc))
                        # Update the diagonals position for next iteration
                        diagonal_pos[0] = tr
                        diagonal_pos[1] = tc

        def build_layouts(row_idx: int=0, queens_left: int=n, accum: List[str]=[]):
            if not queens_left:
                layouts.append(accum.copy())
                return

            if row_idx >= n:
                return
            
            # Every row must have one queen atleast (as n queens in n*n board layout)
            for column in range(0, n):
                tup = (row_idx, column)
                if tup not in columns_seen and diagonals_seen[tup] < 1:
                    mark_availability(row_idx, column, False)
                    accum.append('.'*column + 'Q' + '.'*(n-column-1))
                    build_layouts(row_idx+1, queens_left-1, accum)
                    mark_availability(row_idx, column, True)
                    accum.pop()

        build_layouts()
        return layouts