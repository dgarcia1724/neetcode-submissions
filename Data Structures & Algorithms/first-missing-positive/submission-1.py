# 41. First Missing Positive

# 1. Problem

# Given an unsorted integer array, return the smallest
# positive integer that is missing.
#
# Must run in O(n) time and O(1) auxiliary space.


# 2. Example

# Input: nums = [3, 4, -1, 1]
# Output: 2
#
# Rearrange: [1, -1, 3, 4]
#
# Index 0 correctly contains 1.
# Index 1 should contain 2, but doesn't.
# Therefore, 2 is the smallest missing positive.


# 3. Approach

# Use Cyclic Sort to place each valid positive number
# at its corresponding index: value x -> index x - 1.
#
# For an array of size n, the answer must be between
# 1 and n + 1, so we can ignore values outside [1, n].
#
# After rearranging, return the first missing positive.
# If every number is in its correct position, return n + 1.


# 4. Implementation

class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0

        while i < n:

            # Ignore numbers outside [1, n] because they
            # cannot affect the smallest missing positive.
            if nums[i] <= 0 or nums[i] > n:
                i += 1
                continue

            # Each valid number belongs at index value - 1.
            index = nums[i] - 1

            # # Only swap if the target position doesn't already
            # # contain the same value, preventing infinite swaps.
            # if nums[i] != nums[index]:
            #     nums[i], nums[index] = nums[index], nums[i]

            # # Only advance when no swap is needed.
            # # Otherwise, process the newly swapped-in number.
            # else:
            #     i += 1 

            if nums[i] != nums[index]:
                nums[i], nums[index] = nums[index], nums[i]

                # The incoming value from the left was already processed.
                if index < i:
                    i += 1
            else:
                i += 1

        # The first index containing an incorrect value
        # reveals the smallest missing positive.
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        # If all numbers from 1 through n exist,
        # the smallest missing positive must be n + 1.
        return n + 1


# 5. Time & Space Complexity
#
# Time complexity: O(n)
#
# - O(n) to rearrange the array.
#   Each successful swap places at least one number
#   in its correct position, so at most O(n) swaps occur.
#   The pointer i also advances at most n times.
#
# - O(n) to find the first missing positive.
#
# Total: O(n) + O(n) = O(n).
#
#
# Space complexity: O(1)
#
# - Rearrange the input array in place.
# - Only use a constant number of extra variables.
#
# Where:
# n = number of elements in nums.