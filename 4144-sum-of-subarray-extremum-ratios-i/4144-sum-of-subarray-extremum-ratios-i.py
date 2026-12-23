class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        s=0
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                m=nums[i:j+1]
                m1=min(m)
                m2=max(m)
                s+=m2/m1
        return s