class Solution:
    def findDifference(self, nums1: List[int], nums2: List[int]) -> List[List[int]]:
        x = set(nums1)
        y = set(nums2)
        z = list(x-y)
        a = list(y-x)
        return [z,a]