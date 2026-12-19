class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # K+ 1 FLIGHTS

        prices = [float("inf")] * n

        prices[src] = 0

        for i in range(k+1):
            # tmpPrices
            tmpPrices = prices[::]

            # go through all the flights
            for u,v, p in flights:
                if prices[u] + p < tmpPrices[v]:
                    tmpPrices[v] = prices[u] + p
            prices = tmpPrices
        
        if prices[dst] == float("inf"):
            return -1
        return prices[dst]

        