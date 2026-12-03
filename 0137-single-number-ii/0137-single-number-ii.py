class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d={}
        """for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1"""
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
            if value==1:
                return key