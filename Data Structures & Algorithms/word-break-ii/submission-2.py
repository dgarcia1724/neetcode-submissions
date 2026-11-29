class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        # Convert the dictionary to a set for efficient word lookups.
        wordDict = set(wordDict)

        # Cache all valid sentences that can be formed from each starting index.
        cache = {}

        def dfs(i):
            # Base case: we've successfully segmented the entire string.
            # Return an empty string to represent a valid empty suffix.
            if i == len(s):
                return [""]

            # If we've already solved this subproblem, reuse the cached result.
            if i in cache:
                return cache[i]

            currSentences = []

            # Explore every possible substring starting at index i.
            for j in range(i, len(s)):
                word = s[i:j + 1]

                # Skip substrings that aren't valid dictionary words.
                if word not in wordDict:
                    continue

                # Recursively find all valid sentences from the remaining suffix.
                suffixSentences = dfs(j + 1)

                # Prepend the current word to each valid suffix sentence.
                for suffixSentence in suffixSentences:
                    sentence = word

                    # Only add a space if the suffix is nonempty.
                    if suffixSentence:
                        sentence += " " + suffixSentence

                    currSentences.append(sentence)

            # Cache the result to avoid recomputing overlapping subproblems.
            cache[i] = currSentences
            return currSentences

        # Start from index 0 to find all valid sentences for the entire string.
        return dfs(0)


# Time & Space Complexity
#
# Time complexity: O(m + n * 2^n)
# - O(m) to construct the dictionary set.
# - O(2^n) possible ways to partition the string. 
    # Between every two characters, we have two choices:
    # - Split the string here.
    # - Don't split the string here.
    #
    # For a string of length n, there are n - 1 possible splitting positions.
    #
    # 2^(n-1) = O(2^n) 
    # WE HAVE ⭐⭐\(2^{n-1}\) possible partitions of the complete string. AKA COMBINATIONS⭐⭐⭐

# - O(n) to construct each sentence. 
#----- This includes both the complete sentences in our final result and the partial sentences (suffix sentences) constructed and stored in our cache.
# 
#
#
# Space complexity: O(m + n * 2^n)
# - O(m) upper bound for the dictionary.
# - O(n) for the recursion stack.
# - O(n * 2^n) to store cached sentences and the output.
#
# Where:
# n = length of the string s.
# m = total length of all words in wordDict.


# Key Interview Talking Point
#
# I'm using top-down dynamic programming with memoization because
# multiple recursive paths can reach the same starting index.
# By caching all valid sentences for each suffix, I avoid
# recomputing overlapping subproblems.
# However, the worst-case complexity remains exponential because
# the output itself can contain exponentially many valid sentences.




