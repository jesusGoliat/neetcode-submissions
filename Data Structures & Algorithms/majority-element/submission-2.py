class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = 0
        current = 0
        for x in nums:
            if count == 0 or current == x:
                current = x
                count += 1
            else:
                count -= 1
        return current
