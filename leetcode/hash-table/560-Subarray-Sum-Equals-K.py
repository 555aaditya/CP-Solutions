class Solution:
    def subarraySum(self, a: List[int], k: int) -> int:
        count = 0
        prefixSum = 0
        hashSet = {0:1}

        for num in a:
            prefixSum += num
            diff = prefixSum - k
            count += hashSet.get(diff, 0)
            hashSet[prefixSum] = 1 + hashSet.get(prefixSum, 0)

        return count