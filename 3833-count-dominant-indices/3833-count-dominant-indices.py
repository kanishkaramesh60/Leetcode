class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        s=sum(nums)
        n=len(nums)
        c=0
        for i in range(len(nums)):
            s-=nums[i]
            n-=1
            print(nums[i],s,n)
            if n!=0 and nums[i]>(s/n):
                c+=1
        return c
