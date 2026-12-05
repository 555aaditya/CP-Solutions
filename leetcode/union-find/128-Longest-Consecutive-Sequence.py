class Solution:
    def longestConsecutive(self, arr: List[int]) -> int:
        if not arr:
            return 0

        nums = set(arr)
        _max = 0

        for num in nums:
            if num-1 not in nums:
                c = num
                l = 1
                while c+1 in nums:
                    c += 1
                    l += 1
                
                _max = max(_max, l)

        return max(_max, l)