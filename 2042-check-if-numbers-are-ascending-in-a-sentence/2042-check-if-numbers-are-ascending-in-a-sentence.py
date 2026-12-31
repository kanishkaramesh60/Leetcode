class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        s=s.split()
        a=[]
        for i in s:
            if i.isdigit():
                a.append(int(i))
        for i in range(1,len(a)):
            if a[i]<=a[i-1]:
                return False
        return True