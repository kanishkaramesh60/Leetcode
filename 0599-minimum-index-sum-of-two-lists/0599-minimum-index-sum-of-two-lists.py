class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        a=[]
        b=[]
        for i in range(len(list1)):
            for j in range(len(list2)):
                if list1[i]==list2[j]:
                    a.append(list1[i])
                    b.append(i+j)
        c=[]
        m=min(b)
        for i in range(len(a)):
            if b[i]==m:
                c.append(a[i])
        print(a)
        print(b)
        return c