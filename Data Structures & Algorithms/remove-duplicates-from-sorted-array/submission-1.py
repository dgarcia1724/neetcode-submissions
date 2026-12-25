class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l = 1

        for r in range(1, len(nums)):
            # if diff in current & prev, then write to nums[l] & advance l
            if nums[r-1] != nums[r]:
                nums[l] = nums[r]
                l += 1
        
        return l
        