# 58. Length of Last Word

# Given a string s consisting of words and spaces, return the length of the last word in the string.

# A word is a maximal substring consisting of non-space characters only.


class solution (object):
    def length(self,s:str)->int:

        s=s.strip()
        n=len(s)

        i=-1
        while i>=(-1*n) and s[i]!=" ":
            i-=1

        i+=1
        i*=-1

        return i


s=(input("Enter string "))
obj=solution()
result=obj.length(s)
print(result)