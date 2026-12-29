class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        a=[]
        d=dict(sorted(d.items(),key=lambda x:(-x[1],x[0])))
        n=0
        for i,v in d.items():
            if n<k:
                a.append(i)
                n+=1
        return a