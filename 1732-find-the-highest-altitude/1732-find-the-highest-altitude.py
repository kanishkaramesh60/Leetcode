class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        a=[]
        a.append(0)
        for i in range(len(gain)):
            b=a[-1]+gain[i]
            a.append(b)
        return max(a)