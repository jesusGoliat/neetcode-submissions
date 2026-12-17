class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1]
        right = 1
        for i in range(len(nums)-1):
            left.append(left[-1]*nums[i])
        for i in range(len(nums)-1,-1,-1):
            left[i] *= right
            right *= nums[i]
        return left
        