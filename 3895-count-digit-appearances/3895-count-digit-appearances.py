class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        c=0
        for i in nums:
            i=str(i)
            for j in i:
                if int(j)==digit:
                    c+=1
        return c