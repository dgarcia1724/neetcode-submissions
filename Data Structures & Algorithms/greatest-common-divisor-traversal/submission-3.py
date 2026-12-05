class UnionFind:
    def __init__(self, n):
        self.n = n
        self.Parent = list(range(n + 1))
        self.Size = [1] * (n + 1)

    def find(self, node):
        if self.Parent[node] != node:
            self.Parent[node] = self.find(self.Parent[node])
        return self.Parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)
        if pu == pv:
            return False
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

        factor_index = {}  # f -> index of value with factor f
        for i, n in enumerate(nums):
            f = 2 
            # we pick (n)**(1/2) bc anything past certain point, is only going to remain in duplicates!!! 
            # ----- So we take 1st value (f) & then we take n & keep dividing by f, until cannot anymore bc we get remainder (to get rid of numbers divisible by f, so we only stick to prime factors). => Then we either get new prime number 😱😱😱😱 or a composite number like 15 that we will continue getting prime numbers from by dividing by new f+=1 👍👍👍👍

            # Once, we are done finding all the prime factors up until the (n)**(1/2), we then look at the remaining number
            # ---- We cancelled out potentially every other prime factor except one number that remains. (That number must be prime unless it is 1,
            # bc we tried to keep dividing it by new factors f+=1 /2 /2 /2, /3 /3 /3, etc & it still remained 😱😱😱😱)
            # ---- 
            while f * f <= n:
                if n % f == 0:
                    if f in factor_index:
                        uf.union(i, factor_index[f]) # just union the indexes, bc we only need one node in uf for factor_index[f] to union other nodes to same component.
                    else:
                        factor_index[f] = i 
                    while n % f == 0:
                        n = n // f
                f += 1
            if n > 1: # the remaining number that could not be divided to be 1, is the final prime number to be added 👍👍👍
                if n in factor_index:
                    uf.union(i, factor_index[n])
                else:
                    factor_index[n] = i

        return uf.isConnected()