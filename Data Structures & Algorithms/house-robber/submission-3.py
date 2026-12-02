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