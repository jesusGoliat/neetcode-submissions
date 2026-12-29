class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)
        while left < right:
            count = 1
            middle = (left + right)//2
            prev = 0
            for x in weights:
                prev += x
                if middle - prev < 0:
                    count += 1
                    prev = x
            if count <= days:
                right = middle
            else:
                left = middle + 1
        
        return left

            

        