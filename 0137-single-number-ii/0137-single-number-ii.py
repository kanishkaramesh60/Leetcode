class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        print(d)
        for key,value in d.items():
            if value==1:
                return key