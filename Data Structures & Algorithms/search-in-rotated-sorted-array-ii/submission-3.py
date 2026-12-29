class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        left = 0
        right = len(nums) - 1
        while left <= right:
            middle = (left + right) // 2
            val = nums[middle]
            if target == val:
                return True
            elif val == nums[left]:
                left += 1
            elif val == nums[right]:
                right -= 1
            elif nums[left] < val:
                if nums[left] <= target < val:
                    right = middle - 1
                else:
                    left = middle + 1
            else:
                if val < target <= nums[right]:
                    left = middle + 1
                else:
                    right = middle - 1
        return False                    


        