class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        a=nums[::-1]
        for i in a:
            nums.append(i)
        return nums