class Solution:
    def getLeastFrequentDigit(self, n: int) -> int:
        d={}
        n=str(n)
        for i in n:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:(x[1],x[0])))
        for key,value in d.items():
            return int(key)