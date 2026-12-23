class TrieNode:
    # Children look up and flag for word end
    def __init__(self):
        self.children = {}
        self.is_end = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root

        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]

        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.__searchNode(word)
        return True if node and node.is_end else False

    def startsWith(self, prefix: str) -> bool:
        return True if self.__searchNode(prefix) else False
    
    def __searchNode(self, prefix: str) -> Optional[TrieNode]:
        node = self.root

        for ch in prefix:
            if ch in node.children: node = node.children[ch]
            else: return None
        
        return node