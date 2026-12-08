class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        a=[]
        for key,value in d.items():
            if value==2:
                a.append(key)
        return a