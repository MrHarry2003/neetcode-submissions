class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []

        cols = set()
        # Mathematical property of positive and negative diagonals
        # Example given at the end in comments 
        positive_diagonals = set()  # row + col
        negative_diagonals = set()  # row - col

        board = [["."] * n for _ in range(n)]

        def backtrack(row: int):
            if row == n:
                result.append(["".join(r) for r in board])
                return

            for col in range(n):
                positive = row + col
                negative = row - col

                if (
                    col in cols
                    or positive in positive_diagonals
                    or negative in negative_diagonals
                ):
                    continue

                # Choose
                board[row][col] = "Q"
                cols.add(col)
                positive_diagonals.add(positive)
                negative_diagonals.add(negative)

                # Explore
                backtrack(row + 1)

                # Undo
                board[row][col] = "."
                cols.remove(col)
                positive_diagonals.remove(positive)
                negative_diagonals.remove(negative)

        backtrack(0)
        return result

# 4x4 Chessboard (row, col)
#
#       col
#       0       1       2       3
#   +-------+-------+-------+-------+
# 0 | (0,0) | (0,1) | (0,2) | (0,3) |
#   +-------+-------+-------+-------+
# 1 | (1,0) | (1,1) | (1,2) | (1,3) |
#   +-------+-------+-------+-------+
# 2 | (2,0) | (2,1) | (2,2) | (2,3) |
#   +-------+-------+-------+-------+
# 3 | (3,0) | (3,1) | (3,2) | (3,3) |
#   +-------+-------+-------+-------+
#
#
# POSITIVE-SLOPE DIAGONAL (row + col):
#
#       0       1       2       3
#   +-------+-------+-------+-------+
#   |       |       |       |   X   |
#   +-------+-------+-------+-------+
#   |       |       |   X   |       |
#   +-------+-------+-------+-------+
#   |       |   X   |       |       |
#   +-------+-------+-------+-------+
#   |   X   |       |       |       |
#   +-------+-------+-------+-------+
#
#   (0,3) -> 0+3 = 3
#   (1,2) -> 1+2 = 3
#   (2,1) -> 2+1 = 3
#   (3,0) -> 3+0 = 3
#
#   All have the SAME row + col = 3.
#
#
# NEGATIVE-SLOPE DIAGONAL (row - col):
#
#       0       1       2       3
#   +-------+-------+-------+-------+
#   |   X   |       |       |       |
#   +-------+-------+-------+-------+
#   |       |   X   |       |       |
#   +-------+-------+-------+-------+
#   |       |       |   X   |       |
#   +-------+-------+-------+-------+
#   |       |       |       |   X   |
#   +-------+-------+-------+-------+
#
#   (0,0) -> 0-0 = 0
#   (1,1) -> 1-1 = 0
#   (2,2) -> 2-2 = 0
#   (3,3) -> 3-3 = 0
#
#   All have the SAME row - col = 0.