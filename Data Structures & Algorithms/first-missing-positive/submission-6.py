class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(0,n):
            p = i
            while nums[p] >= 1 and nums[p] <= n and nums[p] != nums[nums[p] - 1]:
                index = nums[p]-1
                nums[p],nums[index] = nums[index],nums[p]
        for idx,x in enumerate(nums):
            if x != idx + 1:
                return idx + 1
        return n + 1


