class Solution:
    def minAdjacentSwaps(self, nums: list[int], a: int, b: int) -> int:
        cnt0 = cnt1 = cnt2 = 0
        ans = 0
        MOD = 10**9 + 7 

        for x in nums:
            if x<a:
                l = 0
            elif x<=b:
                l = 1
            else:
                l = 2

            if l == 0:
                ans += cnt1 + cnt2
                cnt0 += 1

            elif l == 1:
                ans += cnt2
                cnt1 += 1
            
            else:
                cnt2 += 1

        return ans % MOD