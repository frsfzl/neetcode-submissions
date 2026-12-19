class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        out = {}
        for s in strs:
            key = tuple(sorted(s))
            if key in out:
                out[key].append(s)
            else:
                out[key] = []
                out[key].append(s)
        res = []
        for key in out:
            res.append(out[key])
        return res