class Solution:
    def maxTotal(self, nums: List[int], s: str) -> int:
        n = len(nums)
        @lru_cache(None)
        def dp(i, prev_dec):
            if i == n:
                covered = (s[n - 1] == '1' and prev_dec == 1)
                return nums[n - 1] if covered else 0
            best = 0
            if s[i] == '0':
                cur_options = [None]
            else:
                cur_options = [1] if i == 0 else [0, 1]
            for cur_dec in cur_options:
                gain = 0
                if i > 0:
                    covered = (
                        (s[i - 1] == '1' and prev_dec == 1)
                        or
                        (s[i] == '1' and cur_dec == 0)
                    )
                    if covered:
                        gain = nums[i - 1]
                best = max(best, gain + dp(i + 1, cur_dec))
            return best
        return dp(0, None)