class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        d={}
        for i in range(len(list1)):
            for j in range(len(list2)):
                if list1[i]==list2[j]:
                    d.setdefault(i+j,[]).append(list1[i])
        d=dict(sorted(d.items()))
        for key,value in d.items():
            return value
        