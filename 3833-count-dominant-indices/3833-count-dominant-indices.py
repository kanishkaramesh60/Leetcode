class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        s=sum(nums)
        n=len(nums)
        c=0
        for i in range(len(nums)-1):
            s-=nums[i]
            n-=1
            if nums[i]>(s/n):
                c+=1
        return c
