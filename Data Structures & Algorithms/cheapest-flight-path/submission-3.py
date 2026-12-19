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
                # check if starting node is already reachable, so we can possibly pick shorter cost to reach v
                if prices[u] != float("inf"):
                    # check if src price + cost < 
                    if prices[u] + p < tmpPrices[v]:
                        tmpPrices[v] = prices[u] + p
            prices = tmpPrices
        
        if prices[dst] == float("inf"):
            return -1
        return prices[dst]

        