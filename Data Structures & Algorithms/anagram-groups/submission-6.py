class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {} # sorted str : [original strings]
        for s in strs:
            ss = str(sorted(s))
            if ss not in d:
                d[ss] = []
            d[ss].append(s)
        res = []
        for ss in d:
            res.append(d[ss])
        return res