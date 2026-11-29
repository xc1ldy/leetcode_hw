class Solution:
    def firstUniqChar(self, s: str) -> int:
        dt = {}
        for i in s:
            dt[i] = dt.get(i, 0) + 1
        print(dt)
        for id, item in enumerate(s):
            if dt[item] == 1:
                return id

        return -1