# 1. Problem
# Starting with an array of zeros, find the minimum number of
# operations needed to form the target array.
# Each operation increments every element in a contiguous subarray by 1.

# 2. Example
# Input: target = [1, 2, 3, 2, 1]
# Output: 3
#
# [0, 0, 0, 0, 0]
# [1, 1, 1, 1, 1]  Operation 1
# [1, 2, 2, 2, 1]  Operation 2
# [1, 2, 3, 2, 1]  Operation 3

# 3. Approach
# I'll use a greedy approach.
# If the current height is greater than the previous height,
# we need additional operations equal to the difference.
# Otherwise, we can reuse previous operations without starting new ones.

# 4. Implementation
class Solution:
    def minNumberOperations(self, target: List[int]) -> int:
        # The first element requires target[0] operations.
        res = target[0]

        for i in range(1, len(target)):
            # ❤️ HEART OF THE PROBLEM
            # Only increases in height require additional operations.
            if target[i] > target[i-1]:
                res += target[i] - target[i - 1]

        return res


# 5. Time & Space Complexity
# Time complexity: O(n)
# - We iterate through the array once, performing O(1) work per element.
#
# Space complexity: O(1)
# - We only use a constant amount of extra space.
#
# Where:
# n = number of elements in target.