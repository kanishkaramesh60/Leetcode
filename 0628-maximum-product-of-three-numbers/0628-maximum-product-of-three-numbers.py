class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort(reverse=True)
        m=nums[0]*nums[1]*nums[2]
        n=nums[-1]*nums[-2]*nums[0]
        return max(m,n)