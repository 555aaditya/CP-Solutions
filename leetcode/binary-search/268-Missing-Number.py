class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        actualSum = sum(nums)
        finalSum = (n*(n+1))/(2)
        return int(finalSum - actualSum)