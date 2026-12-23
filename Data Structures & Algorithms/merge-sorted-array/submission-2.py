class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        k = len(nums1) - 1
        a = m - 1
        b = n - 1
        while a > -1 and b > -1:
            if nums1[a] > nums2[b]:
                nums1[k] = nums1[a]
                a -= 1
            else:
                nums1[k] = nums2[b]
                b -= 1
            k -= 1
        for i in range(b,-1,-1):
            nums1[k] = nums2[i]
            k -= 1
         




        