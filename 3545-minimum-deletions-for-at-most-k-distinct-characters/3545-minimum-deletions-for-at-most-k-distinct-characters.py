class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        if len(d)<=k:
            return 0
        c=0
        a=dict(sorted(d.items(),key=lambda x:x[1]))
        print(a)
        n=len(d)
        for key,value in a.items():
            c+=value
            n-=1
            print(n,c)
            if n<=k:
                #print(n,c)
                return c
        print(n,c)