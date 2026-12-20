from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        result = 0
        p = defaultdict(int)
        p[0] = 1
        prefix = 0
        for x in nums:
            result += p[prefix + x - k]
            prefix += x
            p[prefix] += 1
        return result 


        