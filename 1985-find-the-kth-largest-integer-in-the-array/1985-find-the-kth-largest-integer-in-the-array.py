class Solution:
    def kthLargestNumber(self, nums: list[str], k: int) -> str:
        nums=list(map(int,nums))
        nums.sort(reverse=True)
        return str(nums[k-1])