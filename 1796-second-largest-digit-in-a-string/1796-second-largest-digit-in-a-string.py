class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isdigit() and int(i) not in a:
                a.append(int(i))
        a.sort(reverse=True)
        if len(a)<=1:
            return -1
        else:
            return a[1]
        