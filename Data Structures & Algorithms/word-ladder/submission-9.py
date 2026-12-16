class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # cat
        # *at, c*t, ca*

        if endWord not in wordList:
            return 0
        
        wordList.append(beginWord)

        patternToWords = collections.defaultdict(list)

        # o(n*m**2) time & space
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j+1:]
                patternToWords[pattern].append(word)
        
        q = collections.deque([beginWord])
        visited = set([beginWord])

        res = 1

        while q:
            for i in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return res

                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j+1:]
                    for nei in patternToWords[pattern]:
                        if nei not in visited:
                            visited.add(nei)
                            q.append(nei)
            res += 1

        return 0


        