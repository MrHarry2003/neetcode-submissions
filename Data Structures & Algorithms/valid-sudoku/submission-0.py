class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_validation = defaultdict(set)
        column_validation = defaultdict(set)
        matrix_validation = defaultdict(set)

        for row in range(len(board)):
            sub_board = board[row]

            for column in range(len(sub_board)):
                num = sub_board[column]
                if(num == '.'): continue
                matrix_index = f'{row//3},{column//3}'

                if(num in row_validation[row]): return False
                if(num in column_validation[column]): return False
                if(num in matrix_validation[matrix_index]): return False

                row_validation[row].add(num)
                column_validation[column].add(num)
                matrix_validation[matrix_index].add(num)
            
        return True

        