# 3. Longest Substring Without Repeating Characters
# Given a string s, find the length of the longest 
# substring without duplicate characters.
# 0 <= s.length <= 105
# s consists of English letters, digits, symbols and spaces.

class Solution:
    def longest(self,s:str)->int:
        n=len(s)
        if n==0:
            return 0
        ans=0
        set1=set({})
        set1.add(s[0])

        i=0
        j=1

        while j<n:
            while s[j] in set1:
                set1.discard(s[i])
                i+=1
            set1.add(s[j])
            j+=1
            ans=max(ans,(j-1))
        return ans


s=input("Enter string: ")
obj=Solution()
result=obj.longest(s)
print(result)