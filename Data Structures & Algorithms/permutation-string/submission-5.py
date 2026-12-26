class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        check_1 = [0]*26
        check_2 = [0]*26
        left = 0
        for x in s1:
            check_1[ord(x)-ord('a')] += 1
        for right,x in enumerate(s2):
            if right-left >= len(s1):
                check_2[ord(s2[left])-ord('a')] -= 1
                left += 1
            check_2[ord(x)-ord('a')] += 1
            if check_1 == check_2:
                return True
        
        return False


        