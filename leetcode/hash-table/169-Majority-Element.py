class Solution:
    def majorityElement(self, arr: List[int]) -> int:
        candidate, count = None, 0
        for num in arr:
            if count == 0:
                candidate = num
            count += (1 if num == candidate else -1)
        return candidate
