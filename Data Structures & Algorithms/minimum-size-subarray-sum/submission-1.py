class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        result = len(nums) + 1
        count = 0
        for right in range(len(nums)):
            count += nums[right]
            while count >= target and left <= right:
                result = min(result,right-left+1)
                count -= nums[left]
                left += 1
        
        result = 0 if result > len(nums) else result
        
        return result