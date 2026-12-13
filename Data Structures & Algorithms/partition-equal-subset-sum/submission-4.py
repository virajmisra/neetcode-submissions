class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False
        dp = set()
        dp.add(0)
        for n in nums:
            newdp = set()
            for e in dp:
                newdp.add(e)
                newdp.add(e+n)
            dp = newdp
        return sum(nums) // 2 in dp 