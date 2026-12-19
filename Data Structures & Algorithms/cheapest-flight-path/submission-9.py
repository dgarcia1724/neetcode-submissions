class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0

        for i in range(k+1):
            tmpPrices = prices[::]

            for u, v, cost in flights:
                if prices[u] != float("inf"):
                    # choose cheapest cost 
                    if tmpPrices[u] + cost < tmpPrices[v]:
                        tmpPrices[v] = prices[u] + cost
            prices = tmpPrices
        
        if prices[dst] != float("inf"):
            return prices[dst]
        return -1
        




        