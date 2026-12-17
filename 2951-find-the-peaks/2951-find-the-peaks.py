class Solution:
    def findPeaks(self, mountain: List[int]) -> List[int]:
        a=[]
        for i in range(1,len(mountain)-1):
            if mountain[i-1]<mountain[i]>mountain[i+1]:
                a.append(i)
        return a