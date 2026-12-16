class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        m=float('inf')
        f=False
        for i in range(len(nums)):
            a=str(nums[i])
            s=0
            for j in a:
                s+=int(j)
            if s==i:
                m=min(s,m)
                f=True
        if f:
            return m
        return -1