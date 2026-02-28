class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.freq = 0


class AutocompleteSystem:
    def __init__(self, k=3):
        self.root = TrieNode()
        self.current_prefix = ""
        self.k = k

    def insert(self, word, freq):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.freq += freq

    def search_prefix(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        results = []
        self._dfs(node, prefix, results)

        # Sort by frequency (desc) then lexicographically
        results.sort(key=lambda x: (-x[1], x[0]))

        return [word for word, _ in results[:self.k]]

    def _dfs(self, node, path, results):
        if node.is_end:
            results.append((path, node.freq))

        for char, child in node.children.items():
            self._dfs(child, path + char, results)

    def input(self, char):
        if char == '#':
            self.insert(self.current_prefix, 1)
            self.current_prefix = ""
            return []

        self.current_prefix += char
        return self.search_prefix(self.current_prefix)


# ==========================
# DRIVER CODE
# ==========================
if __name__ == "__main__":
    system = AutocompleteSystem(k=3)

    system.insert("apple", 5)
    system.insert("app", 3)
    system.insert("application", 7)
    system.insert("banana", 2)

    print(system.input('a'))
    print(system.input('p'))
    print(system.input('p'))
    print(system.input('#'))  # finish word