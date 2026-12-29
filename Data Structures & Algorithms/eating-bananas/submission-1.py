class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        right = max(piles)
        left = 1
        while left < right:
            val = 0
            middle = (left+right)//2
            for x in piles:
                if x % middle != 0:
                    val += 1
                val += x // middle
            if val <= h:
                right = middle
            else:
                left = middle + 1
        return left
