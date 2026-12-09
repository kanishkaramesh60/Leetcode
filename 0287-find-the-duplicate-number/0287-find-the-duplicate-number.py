class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for key,value in d.items():
            if value>1:
                return key