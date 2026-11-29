class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        res = {}
        for item in nums:
            res[item] = res.get(item, 0) + 1
        return sorted(res, key=lambda item: res[item], reverse=True)[:k]
