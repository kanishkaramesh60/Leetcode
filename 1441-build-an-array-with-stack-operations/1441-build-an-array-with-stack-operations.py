class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        a=[]
        for i in range(1,n+1):
            a.append("Push")
            if i not in target:
                a.append("Pop")
            if i==target[-1]:
                break
        return a