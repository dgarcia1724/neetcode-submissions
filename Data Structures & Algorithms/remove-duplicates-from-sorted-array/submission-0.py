# 26. Remove Duplicates from Sorted Array

# 1. Problem

# Remove duplicates from a sorted array in place so that
# each unique element appears exactly once.
# Return the number of unique elements.


# 2. Example

# Input: nums = [1, 1, 2, 2, 3]
# Output: 3
# Modified nums = [1, 2, 3, _, _]
#
# Only the first 3 elements matter.


# 3. Approach

# ⭐ Since the array is sorted, duplicates are adjacent.
# A new unique element is found whenever nums[r] != nums[r - 1].
#
# Use two pointers:
# - r: read pointer that traverses the array.
# - l: write pointer that tracks the next insertion position.
#
# The first element is already unique, so start both
# pointers at index 1.


# 4. Implementation

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l = 1

        for r in range(1, len(nums)):

            # If the current element differs from the previous
            # element, we have found a new unique value.
            if nums[r] != nums[r - 1]:

                # Place the unique element at the next available
                # position and advance the write pointer.
                nums[l] = nums[r]
                l += 1

        # l represents the total number of unique elements.
        return l


# 5. Time & Space Complexity
#
# Time complexity: O(n)
#
# - Traverse the array once using the read pointer.
# - Each iteration performs O(1) work.
#
# Space complexity: O(1)
#
# - Modify the input array in place.
# - Only use two pointer variables.
# - No additional arrays are created.
#
# Where:
# n = number of elements in nums.