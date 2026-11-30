class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        maxHeap = [-stone for stone in stones]
        heapq.heapify(maxHeap)

        while (len(maxHeap) > 1):
            # pop from each & get original value 
            largestStone = heapq.heappop(maxHeap) * - 1 
            secondLargestStone = heapq.heappop(maxHeap) * - 1 

            if largestStone == secondLargestStone:
                continue
            heapq.heappush(maxHeap, -1 * (largestStone-secondLargestStone))
        

        if len(maxHeap) == 0:
            return 0
        return abs(maxHeap[0])
        