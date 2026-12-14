"""
Original problem: https://leetcode.com/problems/implement-trie-prefix-tree
Part of Blind 75
"""

class Trie:

    def __init__(self):
        self.trie = {}

    def insert(self, word: str) -> None:
        root = self.trie
        for char in word:
            root = root.setdefault(char, {})
        root["#"] = True

    def search(self, word: str) -> bool:
        root = self.trie
        for char in word:
            if char not in root:
                return False
            root = root[char]
        return root.get("#", False)

    def startsWith(self, prefix: str) -> bool:
        root = self.trie
        for char in prefix:
            if char not in root:
                return False
            root = root[char]
        return True
        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)