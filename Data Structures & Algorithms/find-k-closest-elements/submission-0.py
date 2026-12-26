# 658. Find K Closest Elements

# 1. Problem

# Given a sorted array arr and two integers k and x,
# return the k closest elements to x in ascending order.
#
# If two elements are equally close to x,
# prioritize the smaller element.


# 2. Example

# Input: arr = [1, 2, 3, 4, 5], k = 4, x = 3
# Output: [1, 2, 3, 4]
#
# Both 1 and 5 are equally distant from x,
# but we prioritize 1 because it is smaller.


# 3. Approach

# Use binary search to find the optimal window.
#
# ⭐ Since the array is sorted, the k closest elements
# must form a contiguous window of size k.
#
# Instead of searching for individual elements,
# binary search for the starting index of the window.
#
# The possible starting indices range from 0 to n - k.
#
# ⭐ Compare two neighboring windows of size k:
#
# Current window: arr[m : m + k]
# Next window:    arr[m + 1 : m + k + 1]
#
# Both windows share k - 1 elements.
# The only difference is that the next window removes
# arr[m] and adds arr[m + k].
#
# If the right element is preferable, shift right.
# Otherwise, keep the current window as a candidate
# and search to the left.
#
# In case of a tie, favor the left window because
# we prioritize smaller elements.


# 4. Implementation

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        # Binary search for the starting index of the optimal window.
        l, r = 0, len(arr) - k

        while l < r:
            m = (l + r) // 2

            # If replacing the leftmost element with the next
            # element on the right improves the window, search right.
            if arr[m + k] - x < x - arr[m] :
                l = m + 1
            else:
                # Otherwise, the optimal window starts at m or earlier.
                r = m

        return arr[l:l + k]


# 5. Time & Space Complexity
#
# Time complexity: O(log(n - k + 1) + k)
#
# - There are n - k + 1 possible starting indices.
# - Binary search: O(log(n - k + 1)).
# - Each comparison takes O(1) time.
# - Creating the result using slicing: O(k).
#
# Total: O(log(n - k + 1) + k)
#
#
# Auxiliary space complexity: O(1)
#
# - Only maintain three binary search pointers.
# - No additional data structures are needed.
#
# Output space complexity: O(k)
#
# - Slicing creates a new array containing k elements.
#
# Where:
# n = number of elements in arr.
# k = number of closest elements to return.