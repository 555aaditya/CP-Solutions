class Solution:
    def majorityElement(self, arr: List[int]) -> List[int]:
        res = []
        candidate1, candidate2, count1, count2 = None, None, 0, 0
        n = len(arr)//3

        for num in arr:
            if num == candidate1:
                count1 += 1
            elif num == candidate2:
                count2 += 1
            elif count1 == 0:
                candidate1, count1 = num, 1
            elif count2 == 0:
                candidate2, count2 = num, 1
            else:
                count1 -= 1
                count2 -= 1
            
        for num in [candidate1, candidate2]:
            if arr.count(num) > n:
                res.append(num)
        
        return res
