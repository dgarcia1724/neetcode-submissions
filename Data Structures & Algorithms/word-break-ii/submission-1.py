class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        # Convert the dictionary to a set for efficient word lookups.
        wordDict = set(wordDict)

        # Cache all valid sentences that can be formed from each starting index.
        cache = {}

        def backtrack(i):
            # Base case: we've successfully segmented the entire string.
            # Return an empty string to represent a valid empty suffix.
            if i == len(s):
                return [""]

            # If we've already solved this subproblem, reuse the cached result.
            if i in cache:
                return cache[i]

            res = []

            # Explore every possible substring starting at index i.
            for j in range(i, len(s)):
                w = s[i:j + 1]

                # Skip substrings that aren't valid dictionary words.
                if w not in wordDict:
                    continue

                # Recursively find all valid sentences from the remaining suffix.
                strings = backtrack(j + 1)

                # Prepend the current word to each valid suffix sentence.
                for substr in strings:
                    sentence = w

                    # Only add a space if the suffix is nonempty.
                    if substr:
                        sentence += " " + substr

                    res.append(sentence)

            # Cache the result to avoid recomputing overlapping subproblems.
            cache[i] = res
            return res

        # Start from index 0 to find all valid sentences for the entire string.
        return backtrack(0)