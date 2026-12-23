class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        s=0
        c=0
        for i in range(len(nums)):
            if i==0 or nums[i]==nums[i-1]:
                c+=1
            else:
                c=1
            s+=c
        return s