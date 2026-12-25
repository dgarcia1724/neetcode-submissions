class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        current = m + n - 1
        first = m - 1
        second = n - 1

        while current >= 0:
            if second < 0 or (first >= 0 and nums1[first] > nums2[second]):
                nums1[current] = nums1[first]
                first -= 1
            else:
                nums1[current] = nums2[second]
                second -= 1
            current -= 1