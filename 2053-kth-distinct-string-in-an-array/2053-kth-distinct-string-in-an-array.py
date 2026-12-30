class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr: 
            d[i]=d.get(i,0)+1
        a=[]
        for i,v in d.items():
            if v==1:
                a.append(i)
        if len(a)<k:
            return ""
        else:
            return a[k-1]