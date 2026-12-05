class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:

        def bs(n):
            l,r=0,n
            while l<=r:
                mid = (l+r)//2
                p = mid**k
                if p<=n:
                    l=mid+1
                else:
                    r=mid-1
            return r

        right = bs(r)
        left = bs(l-1)
        return right-left   

            