class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result = 0
        a = set(nums)
        for x in a:
            if not (x-1) in a:
                count = 0
                while x in a:
                    count += 1
                    x += 1
                result = max(result,count)
        return result
        