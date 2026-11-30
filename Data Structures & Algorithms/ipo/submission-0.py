class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        # I'll use a greedy approach with two heaps.

        # Max heap: stores the profits of all affordable, uncompleted projects.
        # Structure: [-profit, -profit, ...]
        # Root: the highest available profit (negated).
        maxProfit = []

        # Min heap: stores projects that haven't been moved to maxProfit yet.
        # Structure: [(capital, profit), (capital, profit), ...]
        # Root: the project with the lowest capital requirement.
        minCapital = [(c, p) for c, p in zip(capital, profits)]
        heapq.heapify(minCapital)

        # We can complete at most k distinct projects.
        for _ in range(k):

            # While the cheapest project is affordable,
            # move it from minCapital to maxProfit.
            while minCapital and minCapital[0][0] <= w:
                c, p = heapq.heappop(minCapital)  # Extract (capital, profit).

                # Store only the profit because we already know
                # we can afford this project.
                heapq.heappush(maxProfit, -p)  # Insert negated profit.

            # If no affordable projects exist, stop early.
            if not maxProfit:
                break

            # Greedily complete the most profitable affordable project.
            # Pop its negated profit, convert it back, and add it to w.
            w += -heapq.heappop(maxProfit)

        # Return our maximized capital.
        return w

        for _ in range(k):
            while minCapital and minCapital[0][0] <= w:
                c,p = heapq.heappop(minCapital)

                heapq.heappush(maxProfit, -p)
            
            if not maxProfit:
                break
            
            w += - heapq.heappop(maxProfit)

        

        return w


# Time & Space Complexity
#
# Time complexity: O(n log n)⭐⭐⭐
# - O(n) to construct and heapify minCapital. 
#
# - ⭐⭐⭐O(n log n) to transfer projects between the heaps.⭐⭐⭐
#   - O(log n) to pop a project from minCapital.
#   - O(log n) to push its profit into maxProfit.
#   - O(log n) + O(log n) = O(log n) per transfer.
#   - Each of the n projects can be transferred at most once.
#   - O(n * log n) = O(n log n).
#
#   Even though the while loop is nested inside the for loop,
#   at most n projects can be transferred throughout the entire algorithm. 
#
# - O(min(k, n) * log n) to complete projects.
#
# 🧠🧠🧠🧠🧠Even though we have nested loops, each project can only
# be transferred once and completed once. 🧠🧠🧠🧠
#
# Space complexity: O(n)
# - Both heaps combined store at most n projects.
#
# Where:
# n = total number of projects.
# k = maximum number of projects we can complete.


# Key Interview Talking Point
#
# I'm using two heaps to efficiently answer two questions:
#
# minCapital: Which projects can I afford?
# maxProfit: Which affordable project is the most profitable?
#
# Choosing the most profitable affordable project maximizes
# our current capital, which allows us to unlock more projects.
#
# Since profits are nonnegative, our capital never decreases.
# Therefore, choosing a less profitable affordable project
# cannot give us an advantage over choosing the most profitable one.