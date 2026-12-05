class Solution:
    def minimumSwaps(self, nums: list[int]) -> int:
        l, r, swaps = 0, len(nums)-1, 0

        while l<r:
            #skip left if non zero
            while l<r and nums[l]!=0:
                l+=1

            #skip right if zero
            while l<r and nums[r]==0:
                r-=1

            #count swaps
            if l<r:
                swaps += 1
                l += 1
                r -= 1
                
        return swaps