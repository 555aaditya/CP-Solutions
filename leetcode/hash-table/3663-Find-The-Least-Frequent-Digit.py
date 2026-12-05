class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        s = str(n)
        k = len(s)
        freq = {}
        _min = float('inf')
        result = float('inf')
    
        for i in range(k):
            digit = int(s[i])
            freq[digit] = freq.get(digit,0) + 1

        for key, value in freq.items():
            _min = min(_min, value)

        for key, value in freq.items():
            if value == _min:
                result = min(result, key)

        return result