class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n = set(nums)
        mx = 0
        for num in n:
            if num - 1 not in n:
                l = 1
                current = num
                while current + 1 in n:
                    current += 1
                    l += 1
                mx = max(mx,l)
        return mx
