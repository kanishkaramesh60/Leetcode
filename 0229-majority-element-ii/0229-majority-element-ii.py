class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        a=[]
        for key,value in d.items():
            if value>(len(nums)/3):
                a.append(key)
        return a