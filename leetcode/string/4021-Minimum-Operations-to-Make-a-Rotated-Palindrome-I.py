class Solution:
    def minOperations(self, s: str) -> int:
        n = len(s)
        ans = float('inf')

        for k in range(n):
            rotated = s[k:] + s[:k]
            cost = k

            for i in range(n//2):
                a = ord(rotated[i]) - ord('a')
                b = ord(rotated[n-1-i]) - ord('a')
                diff = abs(a-b)

                cost += min(diff, 26-diff)

            ans = min(ans,cost)

        return ans