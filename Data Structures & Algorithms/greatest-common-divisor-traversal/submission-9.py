# 2709. Greatest Common Divisor Traversal

# 1. Problem

# Given an array nums, we can traverse between two distinct
# indices i and j if gcd(nums[i], nums[j]) > 1.
#
# Return True if we can traverse between every pair of indices,
# either directly or indirectly. Otherwise, return False.
#
# Key observation:
# Two numbers have a GCD greater than 1 if and only if
# they share at least one prime factor.
#
# Therefore, we can use Union Find to connect indices
# whose numbers share a prime factor.


# 2. Example

# Input: nums = [2, 3, 6]
# Output: True
#
# Prime factors:
# - 2: [2]
# - 3: [3]
# - 6: [2, 3]
#
# 2 and 6 share prime factor 2.
# 3 and 6 share prime factor 3.
#
# Graph:
#
#     2 ---- 6 ---- 3
#
# Although 2 and 3 do not share a prime factor directly,
# they are indirectly connected through 6.
#
# All indices belong to one connected component.


# 3. Approach

# Use Union Find with prime factorization.
#
# Maintain a hash map that maps each prime factor to the
# index of the first number containing that factor.
#
# For each number:
# - Find its unique prime factors using trial division.
# - If a prime factor already exists in the hash map,
#   union the current index with the stored index.
# - Otherwise, map the prime factor to the current index.
# - Repeatedly divide out the current prime factor to
#   avoid processing the same factor multiple times.
# - If the remaining number is greater than 1 after trial
#   division, it must be a prime factor.
#
# Finally, return whether all indices belong to one
# connected component.
#
# This avoids comparing every possible pair of numbers.


# 4. Implementation

class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.size = [1] * n
        self.components = n

    def find(self, v1):
        # Path halving: point each node to its grandparent
        # to flatten the tree while finding its root.
        while v1 != self.par[v1]:
            self.par[v1] = self.par[self.par[v1]]
            v1 = self.par[v1]

        return v1

    def union(self, v1, v2):
        p1, p2 = self.find(v1), self.find(v2)

        # Same root means both nodes are already connected.
        if p1 == p2:
            return False

        # Union by size: attach the smaller component to the larger one.
        if self.size[p1] < self.size[p2]:
            p1, p2 = p2, p1

        self.size[p1] += self.size[p2]
        self.par[p2] = p1

        # Successfully merging two components reduces
        # the number of connected components by one.
        self.components -= 1

        return True


class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        uf = UnionFind(len(nums))

        # Map each prime factor to the first index containing it.
        factor_index = {}

        # Find the unique prime factors of each number.
        for i, n in enumerate(nums):
            f = 2  # Start with the smallest prime number.

            # We only need to test factors up to sqrt(n)
            # because factors occur in pairs.
            # If n is composite, at least one factor must
            # be less than or equal to sqrt(n).
            while f <= n**(1/2):

                # Since we've already divided out all smaller
                # prime factors, any divisor we discover here
                # must be prime.
                if n % f == 0:

                    # If another number contains this prime factor,
                    # both indices belong to the same component.
                    if f in factor_index:
                        uf.union(i, factor_index[f])

                    # Otherwise, store the first index containing
                    # this prime factor as its representative.
                    else:
                        factor_index[f] = i

                    # Divide out every occurrence of this prime factor
                    # because we only need to process each unique
                    # prime factor once per number.
                    while n % f == 0:
                        n = n / f

                f += 1

            # If the remaining number is greater than 1,
            # it must be prime because we've eliminated
            # all possible smaller prime factors.
            if n > 1:

                # Connect the current index to another index
                # containing the remaining prime factor.
                if n in factor_index:
                    uf.union(i, factor_index[n])
                else:
                    factor_index[n] = i

        # If exactly one connected component remains,
        # every pair of indices is directly or indirectly connected.
        return uf.components == 1


# 5. Time & Space Complexity
#
# Time complexity: O(N * sqrt(M) + N * log(M) * α(N))
#
# - O(N) to initialize Union Find.
#
# - O(N) to iterate through all numbers.
#
# - O(sqrt(M)) in the worst case to factorize each number
#   using trial division.
#
# - O(log(M)) upper bound on the number of unique prime
#   factors per number, since every prime factor is at least 2.
#
# - O(α(N)) amortized time per Union Find operation.
#
# - O(1) average time per hash map operation.
#
# - O(1) to check whether all indices are connected.
#
# Therefore:
# O(N * sqrt(M) + N * log(M) * α(N))
#
# In practice, α(N) is nearly constant, and trial division
# dominates the runtime.
#
# Practical time complexity: O(N * sqrt(M)).
#
#
# Space complexity: O(N + P)
#
# - O(N) for the parent array.
# - O(N) for the size array.
# - O(P) for the hash map storing distinct prime factors
#   across all numbers.
# - O(1) auxiliary space for the iterative find function.
# - O(1) space for the component counter.
#
# Since P <= M, a looser upper bound is O(N + M).
#
#
# Where:
# N = number of elements in nums.
# M = maximum value in nums.
# P = total number of distinct prime factors across nums.
# α(N) = inverse Ackermann function (practically constant).