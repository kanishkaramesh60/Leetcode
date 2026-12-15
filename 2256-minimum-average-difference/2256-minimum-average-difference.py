class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        ans=-1
        m=float('inf')
        t=sum(nums)
        l=0
        for i in range(len(nums)):
            l+=nums[i]
            r=t-l
            l1=(l//(i+1))
            if len(nums)-i-1>0:
                r1=r//(len(nums)-i-1)
            else:
                r1=0
            d=abs(l1-r1)
            if d<m:
                m=d
                ans=i
        return ans