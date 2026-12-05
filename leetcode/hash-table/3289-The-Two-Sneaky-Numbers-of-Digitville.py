class Solution:
    def getSneakyNumbers(self, arr: List[int]) -> List[int]:
        hashSet = {}
        ans = []

        for num in arr:
            hashSet[num] = hashSet.get(num,0) + 1

        for i,count in hashSet.items():
            if count == 2:
                ans.append(i)
        return ans