def _build_palindromes(max_digits: int = 10) -> List[int]:
    pal = []
    for d in range(1, max_digits + 1):
        half = (d + 1) // 2
        for p in range(10 ** (half - 1), 10 ** half):
            s = str(p)
            pal.append(int(s + s[::-1][d % 2:]))
    return pal


_PAL = _build_palindromes()
_EVEN = [v for v in _PAL if v % 2 == 0]
_ODD = [v for v in _PAL if v % 2 == 1]


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        total = 0
        for x in nums:
            arr = _ODD if x & 1 else _EVEN
            i = bisect_left(arr, x)
            best = float('inf')
            for j in (i - 1, i):
                if 0 <= j < len(arr):
                    best = min(best, abs(arr[j] - x))
            total += best // 2
        return total