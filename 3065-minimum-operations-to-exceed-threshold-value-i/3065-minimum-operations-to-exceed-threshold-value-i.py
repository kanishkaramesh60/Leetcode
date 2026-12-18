class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        c=0
        b=nums
        for i in range(len(nums)):
            if min(b)<k:
                c+=1
                b.remove(min(b))
        return c
