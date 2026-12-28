class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            middle = (left + right) // 2
            val = nums[middle]
            if val == target:
                return middle
            elif target > val:
                left = middle + 1
            else:
                right = middle - 1
        return -1 if nums[left] != target else left