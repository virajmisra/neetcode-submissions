class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [0] * (len(nums) + 2)
        i = len(nums) - 1
        while i >= 0:
            dp[i] = max(nums[i] + dp[i+2], dp[i+1])
            i -= 1
        return dp[0]
        
        
        