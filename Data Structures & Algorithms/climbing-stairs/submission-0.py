class Solution:
    def climbStairs(self, n: int) -> int:
        l0 = 1
        l1 = 1
        while n > 1:
            t = l0
            l0 += l1
            l1 = t
            n -= 1
        return l0