class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        window = {}
        l = 0
        r = 0
        res = 1
        maxFreq = 0
        while r < len(s):
            window[s[r]] = window.get(s[r],0) + 1
            maxFreq = max(maxFreq,window[s[r]])
            while l < r and (r-l+1) - maxFreq > k:
                window[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
            r += 1
        return res