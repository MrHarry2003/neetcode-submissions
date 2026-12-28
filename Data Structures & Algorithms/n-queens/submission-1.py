class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []

        cols = set()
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