# 151. Reverse Words in a String

# Given an input string s, reverse the order of the words.

# A word is defined as a sequence of non-space characters. 
# The words in s will be separated by at least one space.

# Return a string of the words in reverse order concatenated by a single space.

# Note that s may contain leading or trailing spaces or multiple spaces between two words. 
# The returned string should only have a single space separating the words. Do not include any extra spaces.


class solution(object):
    def reverse(self,s:str)->str:
        s=s.strip().split()
        s.reverse()

        return " ".join(s)


s=(input("Enter string "))
obj=solution()
result=obj.reverse(s)
print(result)


# class Solution:
#     def reverseWords(self, s: str) -> str:

#         ans = []
#         word = ""

#         for i in s:

#             if i != " ":
#                 word += i

#             else:
#                 if word != "":
#                     ans.append(word)
#                     word = ""

#         if word != "":
#             ans.append(word)

#         result = ""

#         for i in range(len(ans)-1, -1, -1):

#             result += ans[i]

#             if i != 0:
#                 result += " "

#         return result