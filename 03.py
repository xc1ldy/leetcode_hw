class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        for val in nums:
            if nums.count(val):
                for _ in range(nums.count(val)-1):
                    nums.remove(val)
        return len(nums)