class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        d={}
        for i in nums:
            d[i]=d.get(i,0)+1
        for k,v in d.items():
            if v%2==1:
                return False
        return True