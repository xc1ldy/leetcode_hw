def next_str(n: int, nums: list[int]) -> list[int]:
    if n == 1:
        return [1]
    res = [1]
    for i in range(1,n-1):
        res.append(nums[i-1]+nums[i])
    res.append(1)
    return res

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = []
        for i in range(1,numRows+1):
            if i == 1:
                res.append([1])
            else:
                res.append(next_str(i,res[-1]))
        return res
