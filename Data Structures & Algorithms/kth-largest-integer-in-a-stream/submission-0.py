class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # Instead of storing every number in the stream,
        # I'll maintain a min heap containing only the k largest
        # elements we've seen so far.
        #
        # Structure: [num, num, ...]
        # Root: the smallest among the k largest elements,
        # which is exactly the kth largest element overall.
        self.minHeap, self.k = nums, k

        # Convert the initial array into a min heap in O(n) time.
        heapq.heapify(self.minHeap)

        # Remove the smallest elements until the heap
        # contains at most k elements.
        #
        # This ensures we only retain the k largest elements.
        while len(self.minHeap) > k:
            heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        # Insert the new value into our min heap.
        heapq.heappush(self.minHeap, val)

        # If the heap exceeds size k, remove its smallest element
        # because it no longer belongs among the k largest elements.
        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)

        # The heap now contains the k largest elements seen so far.
        # The smallest among them is the kth largest element overall.
        #
        # We can access the root of the min heap in O(1) time.
        return self.minHeap[0]


# Time & Space Complexity
#
# Time complexity:
#
# __init__(): O(n log n) worst case.
# - O(n) to heapify the initial array.
# - O(n - k) heap pops if n > k.
# - Each heap pop takes at most O(log n).
# - O(n) + O(max(0, n - k) * log n) = O(n log n).
#
# add(): O(log k) per call.
# - O(log k) to insert the new value.
# - O(log k) to remove the smallest value if necessary.
# - O(1) to retrieve the root of the heap.
# - O(log k) + O(log k) + O(1) = O(log k).
#
# For m calls to add(): O(m log k).
#
#
# Space complexity: O(k) after initialization.
# - We retain at most k elements between calls.
# - During initialization, the heap initially contains n elements.
# - We reuse the input array rather than allocate a separate heap,
#   so this implementation modifies nums in place.
#
# Where:
# n = number of initial elements.
# k = number of largest elements we need to maintain.
# m = number of calls to add().


# Key Interview Talking Point
#
# I'm using a min heap rather than a max heap because
# I want efficient access to the smallest among the k largest elements.
#
# For example, if k = 3 and we've seen [1, 2, 3, 4, 5],
# we only need to retain [3, 4, 5].
#
# The smallest among these three elements is 3,
# which is the third largest element overall.
#
# Whenever a new number arrives, I insert it and remove
# the smallest element if the heap exceeds size k.
#
# This maintains the invariant that the heap contains
# the k largest elements seen so far, once at least k
# elements have arrived.
#
# This allows us to process each new number in O(log k)
# time and retrieve the kth largest element in O(1) time,
# without storing or sorting the entire data stream.