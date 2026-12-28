from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        check_t = defaultdict(int)
        check_s = defaultdict(int)
        left = 0
        solution = (0,len(s))
        for x in t:
            check_t[x] += 1
        count = len(check_t)
        for right in range(len(s)):
            check_s[s[right]] += 1
            if s[right] in check_t and check_s[s[right]] == check_t[s[right]]:
                count -= 1
            while count <= 0:
                solution = (left,right) if right - left < solution[1]-solution[0] else solution
                if s[left] in check_t and check_s[s[left]] == check_t[s[left]]:
                    count += 1
                check_s[s[left]] -= 1
                left += 1
        return s[solution[0]:solution[1]+1] if solution[1] != len(s) else ""



        
        

        