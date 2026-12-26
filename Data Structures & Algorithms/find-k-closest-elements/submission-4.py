# 3. Approach

# We can binary search directly for the starting index
# of the k-length window.
#
# For any starting index m, we compare the distances
# of arr[m] and arr[m + k] to x.
#
# If arr[m + k] is closer, the window should shift right;
# otherwise, it should stay or shift left.
#
# This narrows down the optimal starting position.


# 4. Implementation

class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        # Set l = 0 and r = n - k (the rightmost valid starting index).
        l, r = 0, len(arr) - k

        while l < r:
            m = (l + r) // 2

            # Compare the distances of arr[m] and arr[m + k] to x.
            leftDist = abs(x - arr[m])
            rightDist = abs(x - arr[m + k])

            # If the right element is closer, the window is too far left.
            if rightDist < leftDist:
                l = m + 1

            # If the left element is closer, search left.
            elif leftDist < rightDist:
                r = m



            # ⭐ EDGE CASE: Equal distances AND identical values.
            # If both values are smaller than x, search right
            # because closer elements may exist there.
            # Conversely, if both values are greater than x,
            # search left.
            # elif arr[m] == arr[m + k] and arr[m] < x:
            elif arr[m+k] < x and arr[m] < x:
                l = m + 1

            # ⭐ TIE-BREAKER: If both distances are equal but
            # the values differ, prioritize arr[m] because
            # it is the smaller element in the sorted array.
            #
            # Also handles identical values greater than
            # or equal to x.
            else:
                r = m

        # Return the subarray starting at index l with length k.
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
# - Only maintain a constant number of variables.
# - No additional data structures are needed.
#
# Output space complexity: O(k)
#
# - Slicing creates a new array containing k elements.
#
# Where:
# n = number of elements in arr.
# k = number of closest elements to return.