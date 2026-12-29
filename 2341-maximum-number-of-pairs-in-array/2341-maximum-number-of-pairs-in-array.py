class Solution:
    def numberOfPairs(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        p=0
        for k,v in d.items():
            p+=v//2
        r=sum(d.values())-(p*2)
        return [p,r]