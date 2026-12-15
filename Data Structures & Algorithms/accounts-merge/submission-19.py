# 1. Problem:
# Given a list of accounts containing names and emails,
# merge accounts that share at least one email.
# Return each merged account with its emails sorted.

# 2. Example:
# Input:  [["John", "a@mail.com", "b@mail.com"],
#          ["John", "b@mail.com", "c@mail.com"],
#          ["Mary", "d@mail.com"]]
#
# Output: [["John", "a@mail.com", "b@mail.com", "c@mail.com"],
#          ["Mary", "d@mail.com"]]

# 3. Approach (Union Find):
# - Treat each account as a node.
# - Use a hashmap to map each email to an account index.
# - If two accounts share an email, union their components.
# - Group emails by their component's root.
# - Sort each group and prepend the account name.

# 4. Implementation:
class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.size = [1] * n

    def find(self, x):
        # Path compression
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]

    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)

        # Already in the same component
        if rootU == rootV:
            return False

        # Attach the smaller component to the larger component
        if self.size[rootU] < self.size[rootV]:
            rootU, rootV = rootV, rootU

        self.parents[rootV] = rootU
        self.size[rootU] += self.size[rootV]
        return True


class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))
        emailToAcc = {}  # Email -> account index

        # Merge accounts that share an email
        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in emailToAcc:
                    uf.union(i, emailToAcc[email])
                else:
                    emailToAcc[email] = i

        # Group unique emails by their component's root
        rootToEmails = defaultdict(list)

        for email, i in emailToAcc.items():
            root = uf.find(i)
            rootToEmails[root].append(email)

        # Sort emails and prepend the account name
        res = []

        for root, emails in rootToEmails.items():
            name = accounts[root][0]
            emails.sort()
            res.append([name] + emails)

        return res


# 5. Time & Space Complexity:
# N = number of accounts
# E = total email occurrences, including duplicates
# U = number of unique emails

# Time: O(E * α(N) + U log U)
# - O(N) to initialize Union Find.
# - O(E * α(N)) to merge accounts.
# - O(U * α(N)) to group unique emails.
# - O(U log U) to sort emails in the worst case.
# - α(N) is the inverse Ackermann function, which is
#   effectively constant for any practical input size.

# Space: O(N + U)
# - O(N) for the Union Find arrays.
# - O(U) for the emailToAcc and rootToEmails hashmaps.
# - O(log N) for the recursive find call stack.