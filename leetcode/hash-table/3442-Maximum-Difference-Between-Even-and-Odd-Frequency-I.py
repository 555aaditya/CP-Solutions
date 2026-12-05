class Solution:
    def maxDifference(self, s: str) -> int:
        freq = Counter(s)
        a_1, a_2 = 0, float('inf')
        
        for freq_c in freq.values():
            if freq_c % 2 == 0:
                a_2 = min( a_2, freq_c)
            else:
                a_1 = max(a_1, freq_c)

        return a_1 - a_2