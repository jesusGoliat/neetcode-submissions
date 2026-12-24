class Solution:
    def twoSum(self,left: int,right: int,target: int, nums: List[int]):
        result = []
        while left < right:
            l = nums[left]
            r = nums[right]
            val = l + r
            if val == target:
                result.append([l,r])
                left += 1
                right -= 1
                while left < right and nums[left-1] == nums[left]:
                    left += 1
                while left < right and nums[right+1] == nums[right]:
                    right -= 1
            elif val < target:
                left += 1
            else:
                right -= 1
        return result
    def threeSum(self, left:int, nums: List[int],target: int) -> List[List[int]]:
        triplet = []
        for i in range(left,len(nums)-2):
            if i > left and nums[i-1] == nums[i]:
                continue
            temp = self.twoSum(i+1,len(nums)-1,target-nums[i],nums)
            for a in temp:
                triplet.append([nums[i]] + a)
     
        return triplet   
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        quadruplet = []
        for i in range(len(nums)-3):
            if i > 0 and nums[i-1] == nums[i]:
                continue
            temp = self.threeSum(i+1,nums,target-nums[i])
            for a in temp:
                quadruplet.append([nums[i]] + a)
        return quadruplet
     


        