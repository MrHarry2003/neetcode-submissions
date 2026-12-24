class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root

        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        
        node.is_end = True

    def search(self, word: str, node: TrieNode=None) -> bool:
        if not node: node = self.root

        for pos, ch in enumerate(word):
            if ch == '.': 
                for keys, child_node in node.children.items():
                    if self.search(word[pos+1: len(word)], child_node): return True
                
            if ch not in node.children: return False
            node = node.children[ch]
        
        return node.is_end
             