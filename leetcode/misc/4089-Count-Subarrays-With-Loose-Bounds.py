class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        n = len(nums)

        ans = 0
        left = 0

        for right in range(n):
            if nums[right] < minK or nums[right] > maxK:
                left = right + 1
            else:
                ans += right - left + 1

        return ans