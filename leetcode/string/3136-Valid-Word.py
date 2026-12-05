class Solution:
    def isValid(self, word: str) -> bool:
        if len(word) < 3:
            return False

        v = 0
        c = 0
        v_set = 'aeiouAEIOU'

        for i in word:
            if i.isalpha():
                if i in v_set:
                    v += 1
                else:
                    c += 1

            elif not i.isdigit():
                return False

        return v >= 1 and c >= 1