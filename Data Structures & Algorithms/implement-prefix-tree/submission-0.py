class TrieNode:
    def __init__(self):
        self.childs={}
        self.isWordEnd = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
        

    def insert(self, word: str) -> None:
        cur = self.root
        for l in word:
            if l not in cur.childs:
                cur.childs[l] = TrieNode() 
            cur = cur.childs[l]
        cur.isWordEnd = True   

    def search(self, word: str) -> bool:
        cur = self.root
        for l in word:
            if l not in cur.childs:
                return False
            cur = cur.childs[l]
        return cur.isWordEnd
            
    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for l in prefix:
            if l not in cur.childs:
                return False
            cur = cur.childs[l]
        return True
        