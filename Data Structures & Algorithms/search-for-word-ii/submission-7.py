class TrieNode:
    def __init__(self):
        self.children: dict[str, TrieNode] = {}
        self.word: str | None = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        if not board or not board[0] or not words:
            return []

        root = TrieNode()

        # Build Trie from words
        for word in words:
            node = root
            for ch in word:
                if ch not in node.children:
                    node.children[ch] = TrieNode()
                node = node.children[ch]
            node.word = word

        rows, cols = len(board), len(board[0])
        found = []

        def dfs(r: int, c: int, node: TrieNode) -> None:
            ch = board[r][c]

            if ch not in node.children:
                return

            child = node.children[ch]

            # Complete word found
            if child.word is not None:
                found.append(child.word)
                child.word = None  # Prevent duplicates

            # Mark current cell as visited
            board[r][c] = '#'

            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] != '#'):
                    dfs(nr, nc, child)

            # Restore board
            board[r][c] = ch

            # Prune exhausted Trie branches
            if not child.children:
                del node.children[ch]

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return found

# Brute Force type solution below :-
# class Solution:
#     def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
#         rows = len(board)
#         columns = 0 if rows == 0 else len(board[0])
#         root_node = self.__build_trie_node_map(board, rows, columns)

#         found_words = []
#         for word in words:
#             if self.__search_word(root_node, word, 0, set()):
#                 found_words.append(word)

#         return found_words

#     def __search_word(self, node: TrieNode, word: str, pos: int, visited: set[TrieNode]) -> bool:
#         if pos == len(word): return True
#         nodes = node.children.get(word[pos], [])

#         for child_node in nodes:
#             if child_node not in visited:
#                 visited.add(child_node)
            
#                 if self.__search_word(child_node, word, pos+1, visited):
#                     return True
                    
#                 visited.remove(child_node)
        
#         return False

#     def __build_trie_node_map(self, board: List[List[int]], rows: int, columns: int) -> TrieNode:
#         nodes_map = {}
#         root_node = TrieNode('*')

#         for i in range(rows):
#             for j in range(columns):
#                 idx_tup = (i,j)
#                 new_node = TrieNode(board[i][j])
#                 nodes_map[idx_tup] = new_node
#                 root_node.children[board[i][j]].append(new_node)
        
#         for i in range(rows):
#             for j in range(columns):
#                 current_node = nodes_map[(i,j)]

#                 if i > 0: 
#                     current_node.children[board[i-1][j]].append(nodes_map[(i-1,j)])
#                 if i < rows-1: 
#                     current_node.children[board[i+1][j]].append(nodes_map[(i+1,j)])
#                 if j > 0: 
#                     current_node.children[board[i][j-1]].append(nodes_map[(i,j-1)])
#                 if j < columns-1: 
#                     current_node.children[board[i][j+1]].append(nodes_map[(i,j+1)])
        
#         return root_node
        
