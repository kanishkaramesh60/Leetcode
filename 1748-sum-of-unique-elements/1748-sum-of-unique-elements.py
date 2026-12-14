class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        s=0
        for key,value in d.items():
            if value==1:
                s+=key
        return s