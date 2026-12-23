class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        i = 0
        result = []
        while i < len(word1) and i < len(word2):
            result.append(word1[i])
            result.append(word2[i])
            i += 1
    
        for k in range(i,len(word1)):
            result.append(word1[k])

        for k in range(i,len(word2)):
            result.append(word2[k])

        return "".join(result)

        