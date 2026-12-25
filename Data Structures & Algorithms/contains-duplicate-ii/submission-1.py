class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool: 
        hashset = set()

        # k + 1
        # Space O(min(k+1, n))


        l = 0
        for r in range(len(nums)):
            if (r - l) > k:
                hashset.remove(nums[l])
                l += 1
            
            #
            if nums[r] in hashset:
                return True
            hashset.add(nums[r])
        
        return False

        