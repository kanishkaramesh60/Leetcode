class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        a=dict(sorted(d.items(), key=lambda x:(x[1],-x[0])))
        b=[]
        for k,v in a.items():
            for j in range(v):
                b.append(k)
        return b