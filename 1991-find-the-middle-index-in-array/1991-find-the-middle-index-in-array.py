class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        t=sum(nums)
        l=0
        r=t
        for i in range(len(nums)):
            r-=nums[i]
            print(l,r)
            if l==r:
                return i
            l+=nums[i]
        return -1