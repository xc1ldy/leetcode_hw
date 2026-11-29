class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = {}
        for ln in strs:
            k = tuple(sorted(ln))
            if k not in res:
                res[k] = []
            res[k].append(ln)
            print(res[k],ln)
        return list(res.values())

        return res