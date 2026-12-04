class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float("inf")] * n
        prices[src] = 0

        for _ in range(k+1):
            tmpPrices = prices[:]

            for u, v, price in flights:
                # i want src to not be inf in prices
                if prices[u] == float("inf"):
                    continue
                # only update tmpPrices[v] if it is lower
                # ---- prices[src] + price
                if prices[u] + price < tmpPrices[v]:
                    tmpPrices[v] = prices[u] + price
            prices = tmpPrices
        

        # return dst price if not inf
        return prices[dst] if prices[dst] != float("inf") else -1






        