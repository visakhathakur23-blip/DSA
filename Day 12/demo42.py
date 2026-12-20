# 49. Group Anagrams 
# Given an array of strings strs,
# group the anagrams together. 
# You can return the answer in any order.

class Solution:
    def sortString(self,s):
        s1=list(s)
        s1.sort()
        return "".join(s1)

    def Anagrams(self,strs:list[str])->list[list[str]]:
        dict={}
        for s in strs:
            key=self.sortString(s)
            if key in dict:
                dict[key].append(s)
            else:
                dict[key]=[s]
        return list (dict.values())

s=input("Enter string s: ").split()
obj=Solution()
result=obj.Anagrams(s)
print(result)