class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if target > nums[-1]:
            return len(nums)
        left = 0
        right = len(nums) - 1
        while left < right:
            middle = (left + right) // 2
            val = nums[middle]

            if target > val:
                left = middle + 1
            else:
                right = middle
        
        return left
             
        