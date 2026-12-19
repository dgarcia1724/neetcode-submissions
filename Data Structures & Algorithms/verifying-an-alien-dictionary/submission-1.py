class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        charToRank = { char: rank  for rank, char in enumerate(order) }

        # go through all characters
        for i in range(1, len(words)):
            # compare this one with last
            word1 = words[i-1]
            word2 = words[i]
            for j in range(len(word1)):
                if j == len(word2):
                    return False
                # compare diff
                if word1[j] != word2[j]:
                    # word1 must have lower rank othewise false
                    if charToRank[word1[j]] > charToRank[word2[j]]:
                        return False
                    # if true then break 
                    break
        
        return True
                
        