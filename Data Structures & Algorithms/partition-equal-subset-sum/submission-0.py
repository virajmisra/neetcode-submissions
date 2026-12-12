class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # every element must be used
        # if sum(s1) = sum(s2), sum(s1) = sum(nums) / 2
        # so we are trying to build a subset where sum = 
        # 
        if sum(nums) % 2 == 1:
            return False
        dp = set()
        dp.add(0)
        for i in range(len(nums)-1,-1,-1):
            newdp = set()
            for n in dp:
                newdp.add(n + nums[i])
                newdp.add(n)
            dp = newdp
        return sum(nums) // 2 in dp
