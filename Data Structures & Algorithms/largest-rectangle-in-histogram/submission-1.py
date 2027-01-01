class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = [] # [index, h] 

        # go through heights & keep only increasing heights 
        # --- if prev height is larger, then pop from stack


        # also, if prev h larger, we can have starting index for current height extend backwards.

        maxArea = 0
        for i, h in enumerate(heights):
            startingIndex = i
            while stack and stack[-1][1] > h:
                prevIndex, prevH = stack.pop()

                width = i - prevIndex
                area = prevH * width
                maxArea = max(area, maxArea)
                startingIndex = prevIndex
            
            stack.append([startingIndex, h])
        

        for i, h in stack:
            area = (len(heights) - i) * h
            maxArea = max(area, maxArea)
        return maxArea
            






        