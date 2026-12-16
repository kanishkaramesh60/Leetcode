class Solution:
    def pivotInteger(self, n: int) -> int:
        t=(n*(n+1))//2
        #for i in range(1,n+1):
        #t+=i
        l=0
        r=t
        for i in range(1,n+1):
            r-=i
            if l==r:
                return i
            l+=i
        return -1