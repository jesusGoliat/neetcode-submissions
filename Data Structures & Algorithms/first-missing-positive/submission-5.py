class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        set_nums = set(nums)
        n = len(set_nums)
        for i in range(1,n+1):
            if not i in set_nums:
                return i
        return n+1
