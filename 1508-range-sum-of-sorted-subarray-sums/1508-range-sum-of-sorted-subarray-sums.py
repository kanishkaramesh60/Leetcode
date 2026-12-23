class Solution:
    def rangeSum(self, nums: list[int], n: int, left: int, right: int) -> int:
        c=[]
        for i in range(len(nums)+1):
            for j in range(i+1,len(nums)+1):
                s=sum(nums[i:j])
                c.append(s)
        c.sort()
        d=0
        for i in range(left-1,right):
            d+=c[i]
        return d%(10**9+7)