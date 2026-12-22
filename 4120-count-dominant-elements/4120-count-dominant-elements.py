class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if len(nums)<=1:
            return 1
        c=0
        for i in range(len(nums)):
            if i==0:
                if nums[i]>=nums[i+1]:
                    c+=1
            elif i==len(nums)-1:
                if nums[i]>=nums[i-1]:
                    c+=1
            else:
                a=(nums[i+1]+nums[i-1])/2
                if nums[i]>=a:
                    c+=1
        return c