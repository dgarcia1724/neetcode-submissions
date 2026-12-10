class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        charIndex ={} # char to index

        for i, char in enumerate(order):
            charIndex[char] = i

        # go through all words, compare 2 at a time char by char


        # if same length, don't slice to save space
        #---- instead go through 1st ones length bc prefix must come 1st 
        #---- if 2nd on runs out early then it is prefix & we must stop

        for i in range(1, len(words)):
            word1 = words[i-1]
            word2 = words[i]

            for j in range(len(word1)):
                if j == len(word2):
                    return False
                if word1[j] != word2[j]:
                    if charIndex[word1[j]] > charIndex[word2[j]]:
                        return False
                    break
        return True






        