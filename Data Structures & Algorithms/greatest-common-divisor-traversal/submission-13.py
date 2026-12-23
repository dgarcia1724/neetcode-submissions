# 2709. Greatest Common Divisor Traversal

# 1. Problem

# Return True if every pair of indices is directly or indirectly
# connected, where two indices are connected if gcd(nums[i], nums[j]) > 1.
#
# Key observation: Two numbers have a GCD > 1 if and only if
# they share at least one prime factor.


# 2. Example

# Input: nums = [2, 3, 6]
# Output: True
#
# Prime factors:
# 2: [2]
# 3: [3]
# 6: [2, 3]
#
#     2 ---- 6 ---- 3
#
# Although 2 and 3 don't share a prime factor,
# they are indirectly connected through 6.


# 3. Approach

# Use Union Find with prime factorization.
#
# - Find the unique prime factors of each number.
# - Map each prime factor to the first index containing it.
# - Union indices that share a prime factor.
# - Return whether exactly one connected component remains.
#
# This avoids comparing every possible pair of numbers.


# 4. Implementation

class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.size = [1] * n
        self.components = n

    def find(self, v1):
        # Path halving: point each node to its grandparent.
        while v1 != self.par[v1]:
            self.par[v1] = self.par[self.par[v1]]
            v1 = self.par[v1]

        return v1

    def union(self, v1, v2):
        p1, p2 = self.find(v1), self.find(v2)

        # Already connected.
        if p1 == p2:
            return False

        # Union by size: attach the smaller component to the larger.
        if self.size[p1] < self.size[p2]:
            p1, p2 = p2, p1

        self.size[p1] += self.size[p2]
        self.par[p2] = p1

        self.components -= 1

        return True


class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        uf = UnionFind(len(nums))

        factorToIndex = {}

        # get all factors
        # 
        for i, num in enumerate(nums):
            f = 2
            while f <= num**(1/2):
                # check if evenly divides w no remainder 
                #-- then add index to hashmap
                if num % f == 0:
                    if f in factorToIndex:
                        uf.union(factorToIndex[f], i)
                    else:
                        factorToIndex[f] = i

                    # check if we can eliminate dups of primary factor
                    # --- make num = remainder
                    while num % f == 0:
                        num //= f

                f += 1

            if num > 1:
                if num in factorToIndex:
                    uf.union(i, factorToIndex[num])
                else:
                    factorToIndex[num] = i
        
        return uf.components == 1




# 5. Time & Space Complexity
#
# Time complexity: O(N * sqrt(M) + N * log(M) * α(N))
#
# - O(N) to initialize Union Find.
# - O(sqrt(M)) to factorize each number.
# - O(log(M)) upper bound on unique prime factors per number.
# - O(α(N)) amortized time per Union Find operation.
# - O(1) average time per hash map operation.
# - O(1) to check the component counter.
#
# Practical time complexity: O(N * sqrt(M)),
# since α(N) is practically constant.
#
#
# Space complexity: O(N + P)
#
# - O(N) for the parent and size arrays.
# - O(P) for the hash map storing distinct prime factors.
# - O(1) for the iterative find function.
# - O(1) for the component counter.
#
# Where:
# N = number of elements in nums.
# M = maximum value in nums.
# P = total number of distinct prime factors across nums.
# α(N) = inverse Ackermann function (practically constant).