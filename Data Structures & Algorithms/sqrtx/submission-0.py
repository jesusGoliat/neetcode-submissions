class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x
        while left < right:
            middle = ((left+right) // 2) + 1
            if middle**2 > x:
                right = middle - 1
            else:
                left = middle
        return left

        