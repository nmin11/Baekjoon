class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        
        patterns = {}
        for word in word_set:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                patterns.setdefault(pattern, []).append(word)
        
        # BFS
        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            word, dist = queue.popleft()

            if word == endWord:
                return dist
            
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                
                for neighbor in patterns.get(pattern, []):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append((neighbor, dist + 1))
                
                patterns[pattern] = []
        
        return 0
        