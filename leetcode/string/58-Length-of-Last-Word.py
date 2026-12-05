class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        cnt = 0
        n = len(s)
        for i in range(n-1,-1,-1):
            if s[i]!=" ":
                cnt+=1
            elif cnt>0:
                break
        return cnt