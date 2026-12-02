from itertools import permutations
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        a=[]
        for i in range(len(nums)+1):
            for j in permutations(nums,i):
                if len(j)==len(nums):
                    a.append(j)
        return a