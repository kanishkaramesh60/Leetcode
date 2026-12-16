class Solution:
    def smallestEqual(self, nums: list[int]) -> int:
        m=float('inf')
        f=False
        for i in range(len(nums)):
            n=i%10
            if n==nums[i]:
                m=min(m,i)
                f=True
        if f:
            return m
        else:
            return -1