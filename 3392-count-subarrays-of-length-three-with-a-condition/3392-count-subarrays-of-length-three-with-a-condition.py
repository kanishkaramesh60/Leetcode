class Solution:
    def countSubarrays(self, nums: List[int]) -> int:
        c=0
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                a=nums[i:j+1]
                if len(a)==3:
                    if a[0]+a[2]==a[1]/2:
                        c+=1
        return c