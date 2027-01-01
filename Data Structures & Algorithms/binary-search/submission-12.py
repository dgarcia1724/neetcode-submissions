# 704. Binary Search

# 1. Problem
# Given a sorted array of distinct integers and a target,
# return the index of the target if it exists.
# Otherwise, return -1.
# The solution must run in O(log n) time.


# 2. Example
# Input: nums = [-1, 0, 2, 4, 6, 8], target = 4
# Output: 3
# Explanation: The target 4 is located at index 3.


# 3. Approach: Binary Search
# Since the array is sorted, we can leverage binary search
# to eliminate half of the remaining search space at each iteration.
#
# We maintain two pointers representing the boundaries
# of our current search space.
#
# At each iteration, we compare the middle element to the target:
# - If they are equal, we return the middle index.
# - If the middle element is smaller, we search the right half.
# - If the middle element is larger, we search the left half.
#
# If the search space becomes empty, the target does not exist.


# 4. Implementation
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Initialize the boundaries of our search space.
        left, right = 0, len(nums) - 1

        # Continue while we have a valid search space.
        while left <= right:
            mid = left + (right - left)//2

            # If we found the target, return its index.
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

        # The search space is exhausted without finding the target.
        return -1


# 5. Time & Space Complexity
# Time: O(log n)
# We eliminate approximately half of the remaining search
# space at each iteration.
#
# Space: O(1)
# We only maintain a constant number of variables,
# regardless of the input size.