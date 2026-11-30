class TrieNode:
    def __init__(self):
        self.childs={}
        self.isEndWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for l in word:
            if l not in cur.childs:
                cur.childs[l] = TrieNode()
            cur = cur.childs[l]
        cur.isEndWord = True 

    def search(self, word: str) -> bool:
        cur = self.root
        def subsearch(cur, subword):
            for i in range(len(subword)):
                if subword[i]  == ".":
                    for ch in cur.childs.values(): 
                        if subsearch(ch, subword[i+1:]):
                            return True
                    return False
                elif subword[i] not in cur.childs:
                    return False
                cur = cur.childs[subword[i]]
                
            return cur.isEndWord
        return subsearch(cur, word)

        
