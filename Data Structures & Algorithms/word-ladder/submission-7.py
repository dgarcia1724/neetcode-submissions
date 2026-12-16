# 1. Problem
# Given beginWord, endWord, and a wordList, find the shortest
# transformation sequence from beginWord to endWord.
# We can change only one character at a time, and every transformed
# word must exist in wordList. Return 0 if no valid sequence exists.


# 2. Example
# beginWord = "hit", endWord = "cog"
# wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
#
# "hit" -> "hot" -> "dot" -> "dog" -> "cog"
# Output: 5 (number of words, not transformations).


# 3. Approach
# I'll model this as an unweighted graph where words are vertices
# and edges connect words that differ by exactly one character.
#
# I'll use BFS because it guarantees the shortest path.
# To efficiently find neighbors, I'll group words by wildcard
# patterns instead of comparing every word against every other word.




# 4. Implementation
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # if endWord not in wordList:
            # return 0


        # Hashmap: {wildcard pattern: list of matching words}.
        # Example: "h*t" -> ["hot", "hit", "hat"].
        nei = collections.defaultdict(list)
        wordList.append(beginWord)


        # Generate all possible wildcard patterns for each word.
        for word in wordList:
            for j in range(len(word)):
                pattern = word[:j] + "*" + word[j + 1 :]
                nei[pattern].append(word)


        visit = set([beginWord])  # Words already visited.
        q = deque([beginWord])   # Words to process in BFS.
        res = 1                 # Number of words in the sequence.


        while q:
            # Process one BFS level at a time.
            for i in range(len(q)):
                word = q.popleft()


                if word == endWord:
                    return res


                # Use wildcard patterns to find one-character neighbors.
                for j in range(len(word)):
                    pattern = word[:j] + "*" + word[j + 1 :]


                    for neiWord in nei[pattern]:
                        # Mark as visited when enqueuing to avoid duplicates.
                        if neiWord not in visit:
                            visit.add(neiWord)
                            q.append(neiWord)


            # Each BFS level adds one word to the sequence.
            res += 1


        return 0




# 5. Time & Space Complexity
#
# Time complexity: O(N * M^2)
# - O(N * M^2) to build the wildcard hashmap.
# - O(N * M^2) for BFS:
#   - Visit at most N words.
#   - Generate M patterns per word, each taking O(M) time.
#   - Explore at most 26 neighbors per pattern: O(1).
#
# Space complexity: O(N * M^2)
# - O(N * M^2) for the hashmap:
#   - N words * M patterns per word * M characters per pattern.
# - O(N * M) for word references in the hashmap's lists.
# - O(N) for the visited set and queue, which store word references.
#
# Where:
# N = number of words.
# M = length of each word.
