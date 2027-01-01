# 35. Search Insert Position

# 1. Problem
# Given a sorted array of distinct integers and a target,
# return the index of the target if it exists.
# Otherwise, return the index where it should be inserted
# to maintain the sorted order.


# 2. Example
# Input: nums = [-1, 0, 2, 4, 6, 8], target = 5
# Output: 4
# Explanation: 5 should be inserted between 4 and 6
# to maintain the sorted order.


# 3. Approach: Binary Search
# Since the array is sorted, we can leverage binary search
# to eliminate half of the remaining search space at each iteration.
#
# We maintain two pointers representing the boundaries
# of our current search space.
#
# If we find the target, we immediately return its index.
#
# Otherwise, once the search space is exhausted, the left
# pointer will represent the first position where an element
# is greater than the target, or the end of the array.
#
# Therefore, the left pointer represents the correct
# insertion position.


# 4. Implementation
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # Initialize the boundaries of our search space.
        left, right = 0, len(nums) - 1

        # Continue while we have a valid search space.
        while left <= right:
            mid = (left + right) // 2

            # If we find the target, return its index.
            if nums[mid] == target:
                return mid

            # Since the array is sorted, we can eliminate
            # the left half, including the middle element.
            elif nums[mid] < target:
                left = mid + 1

            # Otherwise, eliminate the right half,
            # including the middle element.
            else:
                right = mid - 1

        # Once the search space is exhausted, all elements
        # before left are smaller than the target, and all
        # elements at or after left are greater than the target.
        # Therefore, left represents the correct insertion position.

        # Example: nums = [1, 3, 5, 7], target = 4
        # Binary search ends with left = 2 and right = 1.
        # Returning right would incorrectly insert 4 before 3.
        # Returning left correctly inserts 4 before 5,
        # producing [1, 3, 4, 5, 7].
        return left


# 5. Time & Space Complexity
# Time: O(log n)
# We eliminate approximately half of the remaining search
# space at each iteration.
#
# Space: O(1)
# We only maintain a constant number of variables,
# regardless of the input size.