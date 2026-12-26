class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l,r = 0, len(arr) - k

        while l < r:
            m = l+(r-l)//2

            distLeft = abs(arr[m] - x)
            distRight = abs(arr[m+k] - x)

            if distLeft < distRight:
                r = m
            elif distRight < distLeft:
                l = m + 1
            
            elif arr[m] < x and arr[m+k] < x:
                l = m + 1
            
            else:
                r = m
        

        return arr[l:l+k]


        