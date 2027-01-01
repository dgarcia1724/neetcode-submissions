# 84. Largest Rectangle in Histogram

# 1. Problem:
# Given an array of bar heights, where each bar has a width of 1,
# return the area of the largest rectangle that can be formed
# using consecutive bars.


# 2. Examples:
# Input: heights = [7, 1, 7, 2, 2, 4]
# Output: 8
#
# The last four bars have a minimum height of 2.
# Area = width * height = 4 * 2 = 8.
#
# Input: heights = [1, 3, 7]
# Output: 7
#
# The tallest bar alone forms the largest rectangle.
# Area = 1 * 7 = 7.


# 3. Approach (Monotonic Increasing Stack):
# I'll maintain a monotonic increasing stack of (startIndex, height)
# pairs, where startIndex represents the leftmost index that a
# rectangle of that height can extend to.
#
# As I traverse the histogram:
# - If the current bar is taller than or equal to the stack's top,
#   it can be added to the stack.
#
# - If the current bar is shorter, the taller rectangles can no
#   longer extend to the right, so I pop them and calculate their areas.
#
# - The current shorter bar can extend backward to the starting
#   index of the rectangles that were popped.
#
# After processing all bars, any remaining rectangles in the stack
# can extend all the way to the end of the histogram.


# 4. Implementation:
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []  # (startIndex, height)

        for i, height in enumerate(heights):

            # Initially, the current rectangle starts at its own index.
            start = i

            # A shorter bar prevents taller rectangles from
            # extending any further to the right.
            while stack and stack[-1][1] > height:
                index, prevHeight = stack.pop()

                # Calculate the area of the completed rectangle.
                # The current index is excluded because its bar is shorter.
                width = i - index
                area = prevHeight * width
                maxArea = max(maxArea, area)

                # The current shorter rectangle can extend backward
                # to the starting index of the popped rectangle.
                start = index

            # Store the earliest index where this rectangle can begin.
            stack.append((start, height))

        # Any remaining rectangles were never blocked by a shorter bar,
        # so they can extend all the way to the end of the histogram.
        for index, height in stack:
            width = len(heights) - index
            area = height * width
            maxArea = max(maxArea, area)

        return maxArea


# 5. Time & Space Complexity:

# Time: O(N)
# - Traversing the histogram: O(N)
# - Each bar is pushed onto the stack exactly once.
# - Each bar is popped from the stack at most once.
# - Therefore, all stack operations combined take O(N) time.
# - Processing the remaining rectangles in the stack: O(N)
#
# Although we have a nested while loop, each element can only
# be popped once, so the costs are additive, not multiplicative.
#
# Total: O(N)


# Space: O(N)
# - The stack can hold up to N pairs in the worst case,
#   when the heights are in increasing order.
# - Each pair stores two integers: O(1).
# - All other variables take O(1) space.
#
# Total: O(N)
#
# N = number of bars in the histogram.