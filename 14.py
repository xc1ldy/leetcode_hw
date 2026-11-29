class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        if len(nums1) < len(nums2):
            mn, mx = nums1, nums2
        else:
            mn, mx = nums2, nums1

        count = {}
        for num in mx:
            count[num] = count.get(num, 0) + 1

        for num in mn:
            if count.get(num, 0) > 0:
                res.append(num)
                count[num] -=1

        return res