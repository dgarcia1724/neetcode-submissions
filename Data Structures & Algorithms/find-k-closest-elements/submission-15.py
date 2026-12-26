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






            # ⭐ If both values are smaller than x, search right
            # because closer elements may exist there.
            elif arr[m] < x and arr[m + k] < x:
                l = m + 1
            # ⭐ TIE-BREAKER: If both distances are equal but
            # the values differ, prioritize arr[m] because
            # it is the smaller element in the sorted array.
            #
            # Also handles identical values >= x,
            # since closer elements cannot exist to the right.
            else:
                r = m


        # Return the subarray starting at index l with length k.
        return arr[l:l + k]
