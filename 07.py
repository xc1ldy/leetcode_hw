class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        if len(nums1) > len(nums2):
            mx = nums1
        else:
            mx = nums2
        for i in range(len(mx)):
            if mx[i] in nums1 and mx[i] in nums2:
                res.append(mx[i])
        return list(set(res))
