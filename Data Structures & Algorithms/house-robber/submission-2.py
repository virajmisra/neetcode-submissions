class Solution:
    def rob(self, nums: List[int]) -> int:
        o1 = 0
        o2 = 0
        curr = 0
        for i in range(len(nums)-1,-1,-1):
            t = curr
            curr = max(nums[i] + o2, o1)
            o2 = o1
            o1 = curr
        return curr

        dp = [0] * (len(nums) + 2)
        for i in range(len(nums)-1,-1,-1):
            dp[i] = max(nums[i]+dp[i+2],dp[i+1])
        return dp[0]
        