class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for i in range(len(nums1)-1, m-1,-1):
            if nums1[i] == 0:
                nums1.pop(i)
            else: break
        for val in nums2:
            nums1.append(val)
        nums1.sort()