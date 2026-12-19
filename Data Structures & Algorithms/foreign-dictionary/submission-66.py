class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {}
        for w in words:
            for c in w:
                adj[c] = set()
        

        # go through words
        # --- make sure compare 1st to 2nd
        #--- make sure to cycle through 1st & if 2nd ends while all chars equal, then invalid
        for i in range(1, len(words)):
            word1 = words[i-1]
            word2 = words[i]
            for j in range(len(word1)):
                if j == len(word2):
                    return ""
                # compare to see if difference, then put adj[word1 char] = word 2 char in set()
                if word1[j] != word2[j]:
                    adj[word1[j]].add(word2[j])
                    break


        res = []

        visited = set()
        finished = set()

        def dfs(char):
            if char in visited:
                return False
            if char in finished:
                return True
            visited.add(char)

            for nei in adj[char]:
                if not dfs(nei):
                    return False
            
            visited.remove(char)
            finished.add(char)
            res.append(char)
            return True

        for char, hashset in adj.items():
            if not dfs(char):
                return ""

        res.reverse()
        return "".join(res)