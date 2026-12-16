class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        for i in range(len(nums)):
            s=max(nums[:i+1])-min(nums[i:])
            if s<=k:
                return i
        return -1