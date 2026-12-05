class Solution:
    def minimumOperations(self, arr: List[int]) -> int:
        count = [num for num in arr if num%3!=0]
        return len(count)

        