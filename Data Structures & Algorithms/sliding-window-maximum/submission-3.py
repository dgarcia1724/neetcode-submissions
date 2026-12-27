# 239. Sliding Window Maximum

# 1. Problem
# Given an integer array nums and a window of size k,
# return the maximum element in every sliding window.


# 2. Example
# Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
# Output: [3,3,5,5,6,7]
#
# Window          Maximum
# [1,3,-1]           3
# [3,-1,-3]          3
# [-1,-3,5]          5
# [-3,5,3]           5
# [5,3,6]            6
# [3,6,7]            7


# 3. Approach
#
# Maintain a monotonic decreasing deque of indices.
#
# ⭐ Remove smaller elements from the back because
# the incoming element is larger and will remain
# in the window longer.
#
# ⭐ Remove indices from the front when they fall
# outside the current window.
#
# The front of the deque always represents the maximum
# element in the current window.


# 4. Implementation

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()  # Store indices.
        l = r = 0

        while r < len(nums):

            # ⭐ Remove smaller elements because nums[r]
            # is larger and will remain in the window longer.
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            # ⭐ Remove the maximum if its index
            # is outside the current window.
            if l > q[0]:
                q.popleft()

            # Once we have a complete window,
            # record its maximum and slide forward.
            if (r-l+1) ==k:
            # if (r + 1) >= k:
                output.append(nums[q[0]])
                l += 1
            r += 1

        return output


# 5. Time & Space Complexity
#
# Time complexity: O(n)
#
# - Traverse the array once: O(n).
# - Each index is appended to the deque at most once.
# - Each index is removed from the deque at most once.
# - Each deque operation takes O(1) time.
#
# Total: O(n)
#
#
# Auxiliary space complexity: O(k)
#
# - The deque stores at most k indices after removing
#   expired indices (temporarily up to k + 1).
# - All other variables require O(1) space.
#
# Output space complexity: O(n - k + 1)
#
# Where:
# n = number of elements in nums.
# k = size of the sliding window. 