class Solution:
    def maxProfit(self, arr: List[int]) -> int:
        min_ = float('inf')
        max_ = 0

        for num in arr:
            if num < min_:
                min_ = num

            if (num-min_) > max_:
                max_ = num-min_    
        
        return max_