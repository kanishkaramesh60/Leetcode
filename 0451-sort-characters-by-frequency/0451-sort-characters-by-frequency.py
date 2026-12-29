class Solution:
    def frequencySort(self, s: str) -> str:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        a=""
        for k,v in d.items():
            for i in range(v):
                a+=k
        return a