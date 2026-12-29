class Solution:
    def maxDifference(self, s: str) -> int:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        o=[]
        e=[]
        for k,v in d.items():
            if v%2==0:
                e.append(v)
            else:
                o.append(v)
        return max(o)-min(e)