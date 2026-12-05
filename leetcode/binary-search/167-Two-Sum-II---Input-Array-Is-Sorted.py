class Solution:
    def twoSum(self, arr: List[int], k: int) -> List[int]:
        left, right = 0, len(arr)-1

        while left < right:
            sum_ = arr[left] + arr[right]
            if (sum_ == k):
                return [left+1, right+1]
            elif (sum_ < k):
                left += 1
            elif (sum_ > k):
                right -= 1
        return []     