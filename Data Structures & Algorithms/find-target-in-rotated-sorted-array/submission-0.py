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
                if val > nums[right] or (val < nums[right] and target <= nums[right]) :
                    left = middle + 1
                else:
                    right = middle - 1
            else:
                if (val > nums[right] and target <= nums[right]):
                    left = middle + 1
                else:
                    right =  middle  - 1
        return left if nums[left] == target else -1
        