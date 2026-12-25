# 42. Trapping Rain Water

# 1. Problem

# Given an array representing the heights of vertical bars,
# return the total amount of rainwater that can be trapped.


# 2. Example

# Input: height = [4, 2, 0, 3, 2, 5]
# Output: 9
#
# Water trapped at each index: [0, 2, 4, 1, 2, 0]
# Total: 0 + 2 + 4 + 1 + 2 + 0 = 9


# 3. Approach

# The amount of water trapped at any index is determined
# by the shorter of its tallest left and right boundaries.
#
# water[i] = min(leftMax, rightMax) - height[i]
#
# Use two pointers and maintain running max Heights.
#
# ⭐ Always process the side with the smaller maximum.
# If leftMax < rightMax, we know there is a sufficiently tall
# boundary on the right, so leftMax determines the water level
# for the next left position, unless that position is a new maximum.
#
# The same logic applies to the right side.


# 4. Implementation

class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        leftMax, rightMax = height[l], height[r]
        res = 0

        while l < r:

            # Process the side with the smaller maximum
            # because it is the limiting boundary.
            if leftMax < rightMax:
                l += 1

                # Update the maximum before calculating water
                # to ensure the trapped water is never negative.
                leftMax = max(leftMax, height[l])
                res += leftMax - height[l]

            else:
                r -= 1
                rightMax = max(rightMax, height[r])
                res += rightMax - height[r]

        return res


# 5. Time & Space Complexity
#
# Time complexity: O(n)
#
# - Both pointers only move inward.
# - Each iteration moves exactly one pointer.
# - We perform n - 1 iterations for a nonempty array.
# - Each iteration takes O(1) time.
#
# Space complexity: O(1)
#
# - Only maintain two pointers, two running maximums,
#   and the accumulated result.
# - No additional arrays are created.
#
# Where:
# n = number of elements in height.