# 18. 4Sum

# 1. Problem

# Find all unique quadruplets in nums whose sum equals target.
# Each quadruplet must use four distinct indices.


# 2. Example

# Input: nums = [1, 0, -1, 0, -2, 2], target = 0
# Output: [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]


# 3. Approach

# ⭐ Sort the array, fix the first two elements, and reduce
# the remaining problem to Two Sum II using two pointers.
#
# Sorting allows us to:
# - Adjust the sum by moving the left or right pointer.
# - Skip adjacent duplicates to avoid duplicate quadruplets.
#
# If the total is too small, move left forward to increase it.
# If the total is too large, move right backward to decrease it.


# 4. Implementation

class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []

        # Fix the first element and skip duplicate choices.
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Fix the second element and skip duplicate choices
            # for the current first element.
            for j in range(i + 1, n):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # Reduce the remaining problem to Two Sum II.
                left, right = j + 1, n - 1

                while left < right:
                    total = nums[i] + nums[j] + nums[left] + nums[right]

                    if total == target:
                        res.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        right -= 1

                        # Skip duplicate values on both sides
                        # to avoid generating the same quadruplet.
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
                        # while left < right and nums[right] == nums[right + 1]:
                        #     right -= 1

                    # Increase the sum by choosing a larger value.
                    elif total < target:
                        left += 1

                    # Decrease the sum by choosing a smaller value.
                    else:
                        right -= 1

        return res


# 5. Time & Space Complexity
#
# Time complexity: O(n^3)
#
# - Sorting: O(n log n)
# - Choosing the first element: O(n)
# - Choosing the second element: O(n)
# - Two-pointer traversal for each pair: O(n)
#
# Both pointers only move inward, so skipping duplicates
# does not increase the two-pointer traversal beyond O(n).
#
# Total: O(n log n) + O(n * n * n) = O(n^3)
#
#
# Auxiliary space complexity: O(n)
#
# - Python's sorting algorithm (Timsort): O(n) worst case.
# - Two-pointer algorithm: O(1).
#
# Excluding sorting and output, we use O(1) auxiliary space.
#
# Output space: O(q), where q is the number of valid
# unique quadruplets, which can be O(n^3) in the worst case.
#
# Where:
# n = number of elements in nums.
# q = number of unique quadruplets found.