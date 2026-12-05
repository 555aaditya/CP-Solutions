class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        UNIT = 1 << 25
        out = []
        for x in nums:
            q, r = divmod(x, UNIT)
            s = ['z'] * q
            for k in range(24, -1, -1):
                if r >> k & 1:
                    s.append(chr(97 + k))
            out.append(''.join(s))
        return out