class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        i = 0

        while i < len(nums):
            # valid value
            if nums[i] <= 0 or nums[i] > len(nums):
                i += 1
                continue
            
            # correctIndex
            correctIndex = nums[i] - 1

            if nums[correctIndex] == nums[i]:
                i += 1
            else:
                nums[correctIndex], nums[i] = nums[i], nums[correctIndex]
        

        for i in range(len(nums)):
            if nums[i] != i+ 1:
                return i+1
        
        return len(nums) + 1
        