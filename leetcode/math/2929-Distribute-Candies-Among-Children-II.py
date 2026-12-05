from math import comb
class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        def count_ways(x):
            if x < 0:
                return 0
            return comb(x + 2, 2)
    
        total = count_ways(n)
        total -= 3 * count_ways(n - (limit + 1))
        total += 3 * count_ways(n - 2 * (limit + 1))
        total -= count_ways(n - 3 * (limit + 1))
        return total