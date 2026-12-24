class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0

        while i < n:
            # check if this is even valid
            if nums[i] not in range(1, len(nums) + 1):
                i +=1 
                continue

            # and if valid, then make sure to get the number & index it belongs to.
            # --- check if index it belongs to contains number & if not swap
            correctIndex = nums[i] - 1

            if nums[correctIndex] != nums[i]:
                nums[correctIndex], nums[i] = nums[i], nums[correctIndex]
            else:
                i += 1
            #otherwise, skip
        
        # check which is first number not to belong
        for i in range(n):
            if nums[i] != i+1:
                return i + 1
        
        return n + 1
        