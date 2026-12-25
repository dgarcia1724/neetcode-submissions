# 189. Rotate Array

# 1. Problem

# Rotate an array to the right by k steps in place.
# Each rotation moves the last element to the front.


# 2. Example

# Input: nums = [1, 2, 3, 4, 5, 6, 7], k = 3
# Output: [5, 6, 7, 1, 2, 3, 4]
#
# Step 1: Reverse the entire array.
# [7, 6, 5, 4, 3, 2, 1]
#
# Step 2: Reverse the first k elements.
# [5, 6, 7, 4, 3, 2, 1]
#
# Step 3: Reverse the remaining elements.
# [5, 6, 7, 1, 2, 3, 4]


# 3. Approach

# ⭐ Use three reversals to rotate the array in place.
#
# Reversing the entire array moves the last k elements
# to the front, but reverses the relative order of both groups.
#
# Reverse each group individually to restore its original order.
#
# Use k % n because every n rotations return the array
# to its original state.


# 4. Implementation

class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k %= n

        # Reverse a portion of the array in place using two pointers.
        def reverse(l: int, r: int) -> None:
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l, r = l + 1, r - 1

        # Move the last k elements to the front.
        reverse(0, n - 1)

        # Restore the original order of the first k elements.
        reverse(0, k - 1)

        # Restore the original order of the remaining elements.
        reverse(k, n - 1)


# 5. Time & Space Complexity
#
# Time complexity: O(n)
#
# - Reverse the entire array: O(n)
# - Reverse the first k elements: O(k)
# - Reverse the remaining elements: O(n - k)
#
# Total: O(n + k + (n - k))
#      = O(2n)
#      = O(n)
#
#
# Space complexity: O(1)
#
# - All reversals are performed in place.
# - Only use a constant number of variables.
# - No additional arrays are created.
# - The helper function is iterative, not recursive.
#
# Where:
# n = number of elements in nums.
# k = effective number of rotations after k %= n.