class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        c=0
        b=nums
        while True:
            if min(b)<k:
                c+=1
                b.remove(min(b))
            if min(b)>=k:
                break
        return c
