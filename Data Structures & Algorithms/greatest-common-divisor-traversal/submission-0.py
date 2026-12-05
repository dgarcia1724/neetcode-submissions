# 1. Problem
# Given an array of positive integers, we can travel between two
# indices if the GCD of their values is greater than 1.
# Return whether every index is reachable from every other index.


# 2. Example
# Input: nums = [2, 3, 6]
# Output: True
#
# 2 and 6 share prime factor 2.
# 3 and 6 share prime factor 3.
# Therefore, all three indices are connected.


# 3. Approach: Union Find + Prime Factorization
# - Two numbers have a GCD > 1 if they share a prime factor.
# - Instead of comparing every pair, find each number's prime factors.
# - Use a hashmap to map each prime factor to its first seen index.
# - Union indices that share a prime factor.
# - Return whether exactly one connected component remains.


# 4. Implementation
class UnionFind:
    def __init__(self, n):
        self.n = n
        self.Parent = list(range(n + 1))
        self.Size = [1] * (n + 1)

    def find(self, node):
        # Path compression.
        if self.Parent[node] != node:
            self.Parent[node] = self.find(self.Parent[node])
        return self.Parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        if pu == pv:
            return False

        # Union by size.
        self.n -= 1
        if self.Size[pu] < self.Size[pv]:
            pu, pv = pv, pu

        self.Size[pu] += self.Size[pv]
        self.Parent[pv] = pu
        return True

    def isConnected(self):
        return self.n == 1


class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        uf = UnionFind(len(nums))

        factor_index = {}  # Prime factor -> first seen index.

        for i, n in enumerate(nums):
            f = 2  # Start with the smallest prime number.

            # Every composite number has at least one prime factor <= sqrt(n).
            # Beyond sqrt(n), factor pairs repeat in reverse order.
            # Therefore, we only need to search up to sqrt(n).
            snapshot = n
            while f * f <= snapshot:

                # If f divides n evenly, we found a prime factor.
                # f must be prime because all smaller prime factors
                # have already been removed from n.
                if n % f == 0:

                    # If another index shares this prime factor,
                    # connect the two indices.
                    if f in factor_index:
                        uf.union(i, factor_index[f])
                    else:
                        factor_index[f] = i

                    # Remove all occurrences of this prime factor.
                    # We only need to process each distinct prime factor once.
                    # Example: 60 -> 30 -> 15 removes all occurrences of 2.
                    while n % f == 0:
                        n = n // f

                # Move to the next potential factor.
                f += 1

            # As n decreases and f increases, eventually f * f > n.
            # At this point, n is either 1 or a remaining prime number.
            # If n > 1, process this final unprocessed prime factor.
            # Example: 30 -> 15 -> 5, leaving prime factor 5.
            if n > 1:
                if n in factor_index:
                    uf.union(i, factor_index[n])
                else:
                    factor_index[n] = i

        return uf.isConnected()


# 5. Time & Space Complexity
# N = number of elements, M = maximum value in nums.
#
# Time: O(N * sqrt(M) + N * log(M) * α(N))
# - Trial division: O(N * sqrt(M))
# - Union Find operations: O(N * log(M) * α(N))
#
# Space: O(N + M)
# - Union Find: O(N)
# - Prime factor hashmap: O(M) upper bound.