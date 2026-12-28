class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] # previous days & they will be decreasing in temp

        for i,temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                prevIndex = stack.pop()
                res[prevIndex] = i - prevIndex
            stack.append(i)


        return res
         
        