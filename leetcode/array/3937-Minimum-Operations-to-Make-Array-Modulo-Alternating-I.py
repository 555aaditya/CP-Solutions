class Solution:
    def minOperations(self, nums: list[int], k: int) -> int:
        ans = float('inf')

        for x in range(k):
            for y in range(k):
                if x==y:
                    continue
                _o = 0

                for i in range(len(nums)):
                    _r = nums[i]%k
                    _t = x if i%2 == 0 else y

                    _d = abs(_r - _t)
                    _o += min(_d, k-_d)
                ans = min(ans,_o)
        return ans