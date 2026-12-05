class Solution:
    def twoSum(self, arr: List[int], k: int) -> List[int]:
        hash_set = {}
        for i in range(len(arr)):
            if (k-arr[i]) in hash_set:
                return [hash_set[k-arr[i]],i]

            if arr[i] not in hash_set:
                hash_set[arr[i]] = i