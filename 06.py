class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        if sorted(list(set(nums))) != sorted(nums):
            return True
        else:
            return False