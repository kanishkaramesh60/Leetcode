class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        s=0
        for i in range(len(nums)):
            m1=float('inf')
            m2=float('-inf')
            for j in range(i,len(nums)):
                m1=min(m1,nums[j])
                m2=max(m2,nums[j])  
                s+=m2-m1
        return s