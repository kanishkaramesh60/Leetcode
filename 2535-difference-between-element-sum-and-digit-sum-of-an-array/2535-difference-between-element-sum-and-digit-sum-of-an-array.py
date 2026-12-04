class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        e=0
        d=0
        for i in nums:
            e+=i
            s=str(i)
            for j in s:
                d+=int(j)
        return e-d