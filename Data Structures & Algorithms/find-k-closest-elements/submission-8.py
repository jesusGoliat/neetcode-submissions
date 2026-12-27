class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        right = len(arr) - 1
        left = k 
        temp_l = []
        temp_r = []
        while left < right:
            middle = (left + right) // 2
            val = arr[middle]
            if x <= val:
                right = middle
            else:
                left = middle + 1
        left -= 1
        for _ in range(k):
            if left < 0:
                temp_r.append(arr[right])
                right += 1
            elif right >= len(arr):
                temp_l.append(arr[left])
                left -= 1
            elif abs(arr[left] - x) <= abs(arr[right] - x):
                temp_l.append(arr[left])
                left -= 1
            else:
                temp_r.append(arr[right])
                right += 1
        return temp_l[::-1] + temp_r

            






        