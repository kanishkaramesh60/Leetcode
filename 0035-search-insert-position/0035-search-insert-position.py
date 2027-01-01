from bisect import bisect_left
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        i=bisect_left(nums,target)
        return i