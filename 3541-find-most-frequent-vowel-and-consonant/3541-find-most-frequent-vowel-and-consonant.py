class Solution:
    def maxFreqSum(self, s: str) -> int:
        vow={}
        con={}
        for i in s:
            if i in 'aeiou':
                vow[i]=vow.get(i,0)+1
            else:
                con[i]=con.get(i,0)+1
        print(vow)
        print(con)
        vm=cm=0
        for key,value in vow.items():
            vm=max(vm,value)
        for key,value in con.items():
            cm=max(cm,value)
        return vm+cm