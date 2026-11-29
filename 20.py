class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        k = 0
        for i in range(len(nums)):
            if k != nums[i]:
                return k
            k+=1
        return k