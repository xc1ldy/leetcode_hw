class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        for item in nums:
            if nums.count(item) == 1:
                return item
