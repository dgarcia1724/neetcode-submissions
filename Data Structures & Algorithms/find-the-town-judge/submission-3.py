class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # incoming 
        # person -> ppl trust them cnt 
        # outgoing
        # person -> ppl they trust

        incoming = collections.defaultdict(int)
        outgoing = collections.defaultdict(int)

        # go through all edges to get counts 
        for n1, n2 in trust:
            incoming[n2] = incoming.get(n2, 0) + 1
            outgoing[n1] = outgoing.get(n1, 0) + 1

        # go through each person, to see if someone satisfies condition
        for i in range(1, n+1):
            if incoming[i] == (n-1) and outgoing[i] == 0:
                return i

        return -1

