# 125. Valid Palindrome

# A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

# Given a string s, return true if it is a palindrome, or false otherwise.


class Solution (object):
    def isnumeric(self,s):
        x=ord(s)
        if 97<=x<=122 or 65<=x<=90 or 48<=x<=57:
            return True
        else:
            False

    def ispalindrome (self,s:str)->str:
        s=s.lower()
        i=0
        j=len(s)-1

        while i<j:
            if not self.isnumeric(s[i]):
                i+=1
            elif not self.isnumeric(s[j]):
                j-=1
            elif s[i]==s[j]:
                i+=1
                j-=1
            else:
                return False
        return True

s=input("Enter phrase ")
obj=Solution()
result=obj.ispalindrome(s)
print(result)