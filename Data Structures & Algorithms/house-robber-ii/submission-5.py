class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        dp1 = [0] * (len(nums) + 2)
        for i in range(len(nums)-2,-1,-1):
            dp1[i] = max(nums[i] + dp1[i+2], dp1[i+1])
        dp2 = [0] * (len(nums) + 2)
        for i in range(len(nums)-1,0,-1):
            dp2[i] = max(nums[i] + dp2[i+2], dp2[i+1])
        return max(dp2[1],dp1[0])
        