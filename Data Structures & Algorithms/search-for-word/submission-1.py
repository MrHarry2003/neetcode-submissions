class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        if not board or not board[0] or not word: return not word 
        rows, columns, word_len = len(board), len(board[0]), len(word)

        def dfs(r: int, c: int, word_idx: int):
            if word_len == word_idx: return True

            preserved_ch = board[r][c]
            board[r][c] = '#' # Mark as visited
            moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            ch = word[word_idx]

            for move in moves:
                tr, tc = r+move[0], c+move[1]
                
                if(0 <= tr < rows and 0 <= tc < columns and board[tr][tc] != '#' and ch == board[tr][tc]):
                    if dfs(tr, tc, word_idx+1): return True
            
            # Assign the old value back once bactracked
            board[r][c] = preserved_ch
            return False
        
        for i in range(rows):
            for j in range(columns):
                if board[i][j] == word[0] and dfs(i, j, 1): return True
        
        return False
                    