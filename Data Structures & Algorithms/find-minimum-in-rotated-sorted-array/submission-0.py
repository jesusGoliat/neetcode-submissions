class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            middle = (left + right) // 2
            val = nums[middle]
            if val < nums[right]:
                right = middle
            else:
                left = middle + 1
        return nums[left]

