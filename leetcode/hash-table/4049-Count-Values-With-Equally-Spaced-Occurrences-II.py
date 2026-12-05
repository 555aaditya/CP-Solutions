class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        state = {}

        for i, v in enumerate(nums):
            if v not in state:
                state[v] = [1, i, -1, True]
                continue
            s = state[v]
            d = i - s[1]
            if s[0] == 1:
                s[2] = d
            elif d != s[2]:
                s[3] = False
            s[0] += 1
            s[1] = i

        return sum(1 for c, _, _, ok in state.values() if c >= 3 and ok)