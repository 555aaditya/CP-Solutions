class Solution:
    def threeSum(self, arr: List[int]) -> List[List[int]]:
        n = len(arr)
        arr.sort()
        res = []

        for i in range(n):
            l = i+1
            r = n-1
            if (i==0 or arr[i-1] != arr[i]):
                while r > l:
                    s = arr[l] + arr[r]
                    if s == -arr[i]:
                        res.append([arr[i],arr[l],arr[r]])
                        l += 1
                        while(r>l and arr[l-1] == arr[l]):
                            l += 1
                    elif s > -arr[i]:
                        r -= 1
                    elif s < -arr[i]:
                        l += 1
        return res