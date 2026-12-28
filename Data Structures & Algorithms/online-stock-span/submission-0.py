# 901. Online Stock Span

# 1. Problem
# Design a data structure that returns the number of
# consecutive days, including today, where the stock
# price was less than or equal to today's price.


# 2. Example
# Input: prices = [100, 80, 60, 70, 60, 75, 85]
# Output: [1, 1, 1, 2, 1, 4, 6]
#
# Explanation:
# 100 -> 1
#  80 -> 1
#  60 -> 1
#  70 -> 2 (60, 70)
#  60 -> 1
#  75 -> 4 (60, 70, 60, 75)
#  85 -> 6 (80, 60, 70, 60, 75, 85)


# 3. Approach
#
# I would use a monotonic decreasing stack that stores
# pairs of (price, span).
#
# Initially, the span is 1 because today's price
# always counts toward its own span.
#
# ⭐ While the previous price is less than or equal to
# today's price, we pop it and add its entire span
# to today's span.
#
# We can reuse the previously calculated spans instead
# of individually checking every previous day.
#
# ⭐ Once we encounter a greater price, we stop because
# the consecutive sequence has been broken.
#
# Finally, we push today's price and its calculated
# span onto the stack for future calls.
#
# Stack progression:
#
# Price    Stack                              Span
# 100      [(100, 1)]                         1
#  80      [(100, 1), (80, 1)]                1
#  60      [(100, 1), (80, 1), (60, 1)]       1
#  70      [(100, 1), (80, 1), (70, 2)]       2
#  60      [(100, 1), (80, 1), (70, 2),
#                     (60, 1)]                1
#  75      [(100, 1), (80, 1), (75, 4)]       4
#  85      [(100, 1), (85, 6)]                6


# 4. Implementation

class StockSpanner:

    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        span = 1

        # ⭐ Merge the spans of previous prices that
        # are less than or equal to today's price.
        while self.stack and self.stack[-1][0] <= price:
            # prevPrice, prevSpan = self.stack.pop()
            # span += prevSpan 

            # prevPrice, prevSpan = self.stack.pop()
            span += self.stack.pop()[1]

        # Store today's price and span so future calls
        # can reuse the previously calculated result.
        self.stack.append((price, span))

        return span


# 5. Time & Space Complexity
#
# Time complexity: O(1) amortized per next() call
#
# - Each price is pushed onto the stack exactly once.
# - Each price is popped from the stack at most once.
#
# ⭐ Although a single call can take O(n) time,
# n calls require at most n pushes and n pops.
#
# Total across n calls: O(n)
# Amortized per call: O(n / n) = O(1)
# Worst case per call: O(n)
#
#
# Space complexity: O(n)
#
# - In the worst case, prices are strictly decreasing,
#   so all n prices and their spans remain in the stack.
#
# Total: O(n)
# Additional working space per call: O(1)
#
# Where:
# n = total number of calls to next().