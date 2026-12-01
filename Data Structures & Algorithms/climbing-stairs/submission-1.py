class Solution:
    def climbStairs(self, n: int) -> int:
        x = 1
        y = 1
        while n > 1:
            t = x
            x += y
            y = t
            n -= 1
        return x