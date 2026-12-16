class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # check all sequences
        # all nums where (num-1) nott in nums
        if not nums:
            return 0
        s = set(nums)
        res = 1
        for n in nums:
            curr = n - 1
            i = 0
            if curr not in s:
                curr += 1
                while curr in s:
                    curr += 1
                    i += 1
            res = max(res,i)
        return res