class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        a = []
        d = {}
        for i in nums :
            if i in d :
               d[i]+= 1
            else :
                d[i]= 1 
        for i in d:          
            if d[i]== 1:
                a.append(i)
        return a