class Solution:
    def sortColors(self, nums: List[int]) -> None:
        pos_red = 0
        pos_blue = len(nums) - 1
        i = 0
        while i <= pos_blue:
            if nums[i] == 2:
                nums[i],nums[pos_blue] = nums[pos_blue],nums[i]
                pos_blue -= 1
                continue
            if nums[i] == 0:
                nums[i],nums[pos_red] = nums[pos_red],nums[i]
                pos_red += 1
            i += 1
            