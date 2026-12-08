class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        low=0
        high=len(nums)-1
        while low<high:
            m=(low+high)//2
            if m%2==1:
                m-=1
            if nums[m]==nums[m+1]:
                low=m+2
            else:
                high=m
        return nums[high]