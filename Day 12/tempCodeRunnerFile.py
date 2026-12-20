# 387. First Unique Character in a String
# Given a string s, find the first non-repeating
# character in it and return its index. 
# If it does not exist, return -1./


class Solution:
    def unique(self,s:str)->int:
        frq={}
        for i in s:
            if i not in frq:
                frq[i]=1
            else:
                frq[i]+=1

            for i in range (len(s)):
                if frq[s[i]]==1:
                    return i
            return -1

s=input("Enter string: ")
obj=Solution()
result=obj.unique(s)
print(result)