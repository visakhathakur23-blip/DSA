# 242. Valid Anagram
# Given two strings s and t, 
# return true if t is an anagram of s,
# and false otherwise.

# class Solution:
#     def anagram(self,s:str,t:str)->bool:
        # if len(s)!=len(t):
        #     return False    
#         sort1=" ".join(sorted(s))
#         sort2=" ".join(sorted(t))

#         if sort1==sort2:
#             return True
#         else:
#             return False

# s=input("Enter string s: ")
# t=input("Enter string t: ")
# obj=Solution()
# result=obj.anagram(s,t)
# print(result)


# class Solution:
#     def anagram(self,s:str,t:str)->bool:
        # if len(s)!=len(t):
        #     return False    
#         list1=list(s)
#         list2=list(t)

#         list1.sort()
#         list2.sort()

#         if list1==list2:
#             return True
#         else:
#             return False

        

# s=input("Enter string s: ")
# t=input("Enter string t: ")
# obj=Solution()
# result=obj.anagram(s,t)
# print(result)



class Solution:
    def anagram(self,s:str,t:str)->bool:
        if len(s)!=len(t):
            return False
        freq={}
        for i in s:
            if i not in freq:
                freq[i]=1
            else:
                freq[i]+=1

        for i in t:
            if i not in freq:
                freq[i]=1
            else:
                freq[i]-=1

        for i in freq.values():
            if i!=0:
                return False
        return True
        

s=input("Enter string s: ")
t=input("Enter string t: ")
obj=Solution()
result=obj.anagram(s,t)
print(result)