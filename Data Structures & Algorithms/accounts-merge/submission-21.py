class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.size = [1] * n
    
    def find(self, x):
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    
    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)

        if rootU == rootV:
            return False
        
        if self.size[rootU] < self.size[rootV]:
            rootU, rootV = rootV, rootU
        
        self.size[rootU] += self.size[rootV]
        self.parents[rootV] = rootU

        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        uf = UnionFind(len(accounts))

        # merge accounts w shared emails, so one root for accounts w same email
        # use hashmap to map email to account, so we can store unique emails & also find dups

        emailToAccount = {}
        for i in range(len(accounts)):
            for j in range(1, len(accounts[i])):
                email = accounts[i][j]
                if email in emailToAccount:
                    uf.union(i, emailToAccount[email])
                else:
                    emailToAccount[email] = i
        
        # put emails into shared account, shared account has a single root
        rootToEmails = collections.defaultdict(list)
        for email, acc in emailToAccount.items():
            root = uf.find(acc)
            rootToEmails[root].append(email)
        
        # have res & put name, sorted emails
        res = []
        for root, emails in rootToEmails.items():
            name = accounts[root][0]
            emails.sort()
            res.append([name] + emails)
        return res


        











        