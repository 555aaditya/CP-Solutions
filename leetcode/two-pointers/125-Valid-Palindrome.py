class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        for i in set(s):
            if not i.isalnum():
                s = s.replace(i,"")
        return s == s[::-1]
            

        