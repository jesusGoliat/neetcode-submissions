class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2
            val = nums[middle]

            if val == target:
                return middle

            # Left half is sorted
            if nums[left] <= val:
                if nums[left] <= target < val:
                    right = middle - 1
                else:
                    left = middle + 1

            # Right half is sorted
            else:
                if val < target <= nums[right]:
                    left = middle + 1
                else:
                    right = middle - 1

        return -1